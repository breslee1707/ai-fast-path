# GenAI 02 — Next-token prediction

Demo cho video **"ChatGPT thực chất có 'hiểu' bạn nói gì không?"**

Chứng minh trực quan: một mô hình ngôn ngữ (GPT-2) không "hiểu" — nó chỉ **đoán từ tiếp theo** dựa trên xác suất, rồi lặp lại thật nhanh để tạo thành câu.

## Demo làm gì

1. **Top-5 từ kế tiếp** — đưa vào câu dở dang `"Hà Nội là thủ đô của"`, in ra 5 từ model đoán sẽ đứng kế, kèm xác suất %.
2. **Sinh dần từng từ** — bắt đầu từ `"Trí tuệ nhân tạo đang"`, mỗi bước lấy từ có xác suất cao nhất nối vào câu, in ra câu dài dần.

## Chạy

```bash
# từ thư mục demos/
python -m venv .venv
.venv\Scripts\activate
pip install -r genai-02-next-token/requirements.txt
python genai-02-next-token/demo.py
```

Lần chạy đầu sẽ tải model `NlpHUST/gpt2-vietnamese` (~500MB) về cache HuggingFace.

Xem [`expected-output.txt`](expected-output.txt) để đối chiếu output thật đã dùng trong video.

## Model

`NlpHUST/gpt2-vietnamese` — GPT-2 (~124M tham số) fine-tune tiếng Việt. Chạy CPU tốt, không cần GPU.
