# HuyG AI — Demos

Source code cho các video trên kênh **HuyG AI** (video tech tiếng Việt về AI/ML).

Mỗi video có một cảnh **"gõ code → chạy → ra output thật"**. Toàn bộ code trong các cảnh đó nằm ở đây, chạy được thật — output hiện trên video là output thật capture từ máy, không dàn dựng.

## Cấu trúc

Mỗi folder = 1 video, đặt tên `<series>-<số>-<slug>`:

| Folder | Video | Series |
|--------|-------|--------|
| [`genai-02-next-token`](genai-02-next-token) | ChatGPT thực chất có "hiểu" bạn nói gì không? | GenAI |
| [`hiring-agent-tutorial`](hiring-agent-tutorial) | Tự build AI chấm điểm CV (tutorial cho newbie) | GenAI |

## Cách chạy một demo

```bash
# tạo venv chung 1 lần
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r <folder>/requirements.txt

# chạy
python <folder>/demo.py
```

Mỗi folder có `expected-output.txt` — output thật của lần chạy đã dùng trong video, để đối chiếu.

---
*Kênh HuyG AI — Lê Ngọc Gia Huy*
