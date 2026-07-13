"""
Next-token prediction — ChatGPT thực chất chỉ đoán TỪ TIẾP THEO.
Demo cho video HuyG AI "GenAI 02".

Chạy: python demo.py
"""
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

sys.stdout.reconfigure(encoding="utf-8")   # in tiếng Việt trên Windows

MODEL = "NlpHUST/gpt2-vietnamese"   # GPT-2 ~124M, chạy được trên CPU

print(f"Đang tải model {MODEL} ...")
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL)
model.eval()


def top_next_tokens(cau: str, k: int = 5):
    """In ra top-k từ mà model đoán sẽ đứng kế tiếp, kèm xác suất."""
    ids = tok(cau, return_tensors="pt").input_ids
    with torch.no_grad():
        logits = model(ids).logits[0, -1]        # điểm số cho từ kế tiếp
    probs = torch.softmax(logits, dim=-1)         # đổi thành xác suất
    top = torch.topk(probs, k)
    print(f'\nCâu vào: "{cau}..."')
    print("AI đoán từ tiếp theo:")
    for prob, idx in zip(top.values, top.indices):
        tu = tok.decode(idx).strip()
        print(f"   {prob.item():6.1%}  →  {tu!r}")


def sinh_dan(cau: str, so_tu: int = 12):
    """Sinh từng từ một, nối vào câu — đây chính là cách ChatGPT 'viết'."""
    ids = tok(cau, return_tensors="pt").input_ids
    print(f'\nBắt đầu từ: "{cau}"')
    for _ in range(so_tu):
        with torch.no_grad():
            logits = model(ids).logits[0, -1]
        nxt = torch.argmax(logits)                # lấy từ xác suất cao nhất
        ids = torch.cat([ids, nxt.view(1, 1)], dim=1)
        print("  ", tok.decode(ids[0]))


if __name__ == "__main__":
    top_next_tokens("Hà Nội là thủ đô của")
    sinh_dan("Trí tuệ nhân tạo đang")
    print("\n=> Không hề 'hiểu'. Chỉ là đoán từ tiếp theo, lặp lại thật nhanh.")
