from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


BG = "#f4f4f0"
INK = "#181820"
RED = "#c51a4a"
AMBER = "#b45309"
GREEN = "#3f6212"
BLUE = "#1f4ed8"
OUT = Path(__file__).resolve().parent


def make_data():
    x = np.linspace(-2.0, 2.0, 81)
    noise = 0.12 * np.sin(4.2 * x) + 0.05 * np.cos(9.0 * x)
    y = 1.8 * x - 0.7 + noise
    return x, y


def loss_and_gradient(params, x, y):
    bias, weight = params
    error = bias + weight * x - y
    loss = np.mean(error**2)
    gradient = np.array([2.0 * np.mean(error), 2.0 * np.mean(error * x)])
    return loss, gradient


def run_gradient_descent(lr, x, y, steps=180, divergence_limit=1e8):
    params = np.array([3.2, -2.6], dtype=float)
    losses = []
    trajectory = [params.copy()]
    diverged = False

    for _ in range(steps):
        loss, gradient = loss_and_gradient(params, x, y)
        losses.append(loss)
        if not np.isfinite(loss) or loss > divergence_limit:
            diverged = True
            break
        params -= lr * gradient
        trajectory.append(params.copy())

    final_loss, _ = loss_and_gradient(params, x, y)
    if not np.isfinite(final_loss) or final_loss > divergence_limit:
        diverged = True
    return {
        "lr": lr,
        "losses": np.asarray(losses),
        "trajectory": np.asarray(trajectory),
        "final_loss": final_loss,
        "diverged": diverged,
    }


def style_axes(ax):
    ax.set_facecolor(BG)
    ax.tick_params(colors=INK, labelsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(INK)
    ax.grid(color="#d8d8d1", linewidth=0.8, alpha=0.8)


def plot_loss_curves(results):
    fig, ax = plt.subplots(figsize=(10.8, 6.2), facecolor=BG)
    specs = [
        (results[0], AMBER, "QUÁ THẤP · LR 0.0005"),
        (results[1], GREEN, "VỪA · LR 0.05"),
        (results[2], RED, "QUÁ CAO · LR 0.95"),
    ]
    for result, color, label in specs:
        values = np.clip(result["losses"], 1e-4, 1e8)
        ax.plot(np.arange(len(values)), values, color=color, linewidth=3.4, label=label)
    ax.set_yscale("log")
    ax.set_xlim(0, 180)
    ax.set_ylim(1e-3, 1e8)
    ax.set_xlabel("Vòng lặp", color=INK, fontsize=12, fontweight="bold")
    ax.set_ylabel("MSE loss · thang log", color=INK, fontsize=12, fontweight="bold")
    ax.set_title("CÙNG MODEL + DATA · CHỈ ĐỔI LEARNING RATE", loc="left", color=INK, fontsize=18, fontweight="bold")
    style_axes(ax)
    legend = ax.legend(loc="upper right", frameon=True, facecolor=BG, edgecolor=INK, fontsize=11)
    for text in legend.get_texts():
        text.set_color(INK)
    fig.tight_layout()
    fig.savefig(OUT / "loss_curves.png", dpi=200, facecolor=BG)
    plt.close(fig)


def plot_trajectories(results, x, y):
    bias_grid = np.linspace(-4.5, 5.0, 260)
    weight_grid = np.linspace(-4.5, 5.0, 260)
    bb, ww = np.meshgrid(bias_grid, weight_grid)
    surface = np.mean((bb[..., None] + ww[..., None] * x - y) ** 2, axis=-1)

    fig, ax = plt.subplots(figsize=(10.8, 6.2), facecolor=BG)
    levels = np.geomspace(max(surface.min(), 0.004), min(surface.max(), 140), 15)
    ax.contourf(bb, ww, surface, levels=levels, cmap="Greys", alpha=0.18)
    ax.contour(bb, ww, surface, levels=levels, colors=BLUE, alpha=0.28, linewidths=1.0)

    specs = [
        (results[0], AMBER, "LR 0.0005", "--"),
        (results[1], GREEN, "LR 0.05", "-"),
    ]
    for result, color, label, line_style in specs:
        path = result["trajectory"]
        ax.plot(path[:, 0], path[:, 1], color=color, linewidth=3.2, linestyle=line_style, marker="o", markersize=3.0, markevery=max(1, len(path) // 16), label=label)

    runaway = np.clip(results[2]["trajectory"][:7], [-4.45, -4.45], [4.95, 4.95])
    ax.plot(runaway[:, 0], runaway[:, 1], color=RED, linewidth=3.0, marker="x", markersize=8, label="LR 0.95")
    ax.annotate(
        "VĂNG KHỎI KHUNG",
        xy=(runaway[1, 0], runaway[1, 1]),
        xytext=(-3.7, 3.25),
        color=RED,
        fontsize=11,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": RED, "linewidth": 2.0},
    )
    ax.scatter([-0.7], [1.8], s=150, marker="*", color=INK, zorder=9, label="Đáy thật")
    ax.set_xlim(-4.5, 5.0)
    ax.set_ylim(-4.5, 5.0)
    ax.set_xlabel("bias w0", color=INK, fontsize=12, fontweight="bold")
    ax.set_ylabel("weight w1", color=INK, fontsize=12, fontweight="bold")
    ax.set_title("QUỸ ĐẠO THAM SỐ TRÊN MẶT LOSS", loc="left", color=INK, fontsize=18, fontweight="bold")
    style_axes(ax)
    legend = ax.legend(loc="upper right", frameon=True, facecolor=BG, edgecolor=INK, fontsize=11)
    for text in legend.get_texts():
        text.set_color(INK)
    fig.tight_layout()
    fig.savefig(OUT / "trajectories.png", dpi=200, facecolor=BG)
    plt.close(fig)


def main():
    x, y = make_data()
    learning_rates = [0.0005, 0.05, 0.95]
    results = [run_gradient_descent(lr, x, y) for lr in learning_rates]

    print("Cung model + data | 180 vong lap")
    for result in results:
        if result["diverged"]:
            print(f"LR={result['lr']:<7g} | PHAN KY | dung o vong {len(result['losses'])} | loss > 1e8")
        else:
            print(f"LR={result['lr']:<7g} | loss cuoi = {result['final_loss']:.6f}")

    plot_loss_curves(results)
    plot_trajectories(results, x, y)
    print("Da luu: loss_curves.png, trajectories.png")


if __name__ == "__main__":
    main()
