# AI Chấm Điểm CV — bản tutorial cho newbie 🇻🇳

Một project AI **nhỏ, chạy được thật**, giúp bạn hiểu cách build một "AI agent" xử lý
tài liệu từ đầu đến cuối. Đưa vào 1 file **CV (PDF)**, AI sẽ **trích xuất thông tin có cấu
trúc** rồi **chấm điểm ứng viên** theo 4 tiêu chí, kèm **bằng chứng giải thích được**.

> Bản này được **rút gọn & Việt hóa** từ dự án mã nguồn mở
> [`interviewstreet/hiring-agent`](https://github.com/interviewstreet/hiring-agent)
> để dễ học. Mình đã bỏ bớt phần phức tạp (đọc GitHub, cache, xuất CSV, chạy model local)
> và đổi sang dùng **Gemini API (free)** cho newbie dễ bắt đầu. So sánh "bản gốc vs bản này"
> ở cuối file.

---

## 1. Project này làm gì?

```
   CV.pdf                                                         Báo cáo điểm
     │                                                                 ▲
     ▼                                                                 │
 ┌─────────┐   text   ┌──────────────────┐  CV có   ┌──────────────┐  │
 │  ĐỌC    │ ───────▶ │   TRÍCH XUẤT     │ cấu trúc │  CHẤM ĐIỂM   │ ─┘
 │  PDF    │          │  (Gemini + schema)│ ───────▶ │ (Gemini+tiêu │
 └─────────┘          └──────────────────┘          │    chí)      │
  pymupdf4llm          basics/work/edu/...           └──────────────┘
                       skills/projects
```

Cả pipeline chỉ có **3 bước**: **đọc PDF → trích xuất → chấm điểm**. Mỗi bước là 1 file Python
riêng, đọc là hiểu.

---

## 2. Cài đặt (5 phút)

Yêu cầu: **Python 3.10+**.

```bash
# 1) Tải code về
git clone <repo-của-bạn>/hiring-agent-tutorial
cd hiring-agent-tutorial

# 2) Tạo môi trường ảo (venv) riêng cho project
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Mac / Linux

# 3) Cài thư viện
pip install -r requirements.txt

# 4) Lấy API key MIỄN PHÍ của Gemini (không cần thẻ tín dụng):
#    https://aistudio.google.com/apikey
#    rồi tạo file .env từ mẫu và dán key vào:
copy .env.example .env         # Windows  (Mac/Linux: cp .env.example .env)
#    mở .env, điền:  GEMINI_API_KEY=AIza...
```

> 💡 **Free tier Gemini** (tháng 7/2026): ~1.500 request/ngày, 15 request/phút — thừa sức
> chạy tutorial này. Mỗi lần chấm 1 CV tốn ~6 request (5 phần trích xuất + 1 chấm điểm).

---

## 3. Chạy thử

```bash
python main.py sample/sample_resume.pdf
```

Có sẵn 1 CV mẫu (`sample/sample_resume.pdf` — ứng viên thực tập giả định) để chạy ngay.
Muốn chấm CV của bạn? Thay bằng đường dẫn file PDF bất kỳ:

```bash
python main.py "C:\Duong\Dan\cv-cua-ban.pdf"
```

Chương trình sẽ in ra: điểm từng nhóm + bằng chứng, điểm thưởng/trừ, tổng điểm,
điểm mạnh và điểm cần cải thiện. (Con số cụ thể do model quyết định nên mỗi lần
có thể lệch chút.)

📄 File [`expected-output.txt`](expected-output.txt) là **output thật** của một lần chạy CV
mẫu, để bạn đối chiếu xem mình chạy có ra kết quả tương tự không.

---

## 4. Hiểu code — đọc theo thứ tự này

| File | Vai trò | Khái niệm cốt lõi bạn học được |
|------|---------|-------------------------------|
| [`models.py`](models.py) | Khai báo "khuôn" dữ liệu bằng Pydantic | **Structured output**: bắt AI trả JSON đúng khuôn |
| [`config.py`](config.py) | Đọc API key & model từ `.env` | Không hard-code secret vào code |
| [`llm.py`](llm.py) | Nơi **duy nhất** gọi Gemini | Gom mọi lời gọi AI vào 1 hàm `ask_json()` |
| [`prompts/`](prompts/) | Các câu "nói với AI" (file `.jinja`) | **Prompt templating**: tách lời nhắc khỏi code |
| [`extract.py`](extract.py) | Bước 1+2: PDF → text → CV có cấu trúc | Chia việc lớn thành nhiều prompt nhỏ, mỗi prompt 1 phần |
| [`evaluate.py`](evaluate.py) | Bước 3: chấm điểm kèm bằng chứng | Prompt "chấm điểm có căn cứ" (explainable) |
| [`main.py`](main.py) | Nối 3 bước & in báo cáo | Ghép pipeline hoàn chỉnh |

### 3 khái niệm quan trọng nhất

1. **Structured output (đầu ra có cấu trúc).** Bình thường LLM trả về chữ tự do, rất khó
   dùng trong code. Ở đây ta khai báo trước một class Pydantic (ví dụ `Work`) rồi truyền cho
   Gemini qua `response_schema`. Gemini **buộc phải** trả JSON đúng khuôn đó → ta nhận về
   object Python dùng ngay, không phải tự cắt chuỗi/parse thủ công. Xem `llm.ask_json()`.

2. **Pipeline nhiều bước.** Một "AI agent" thường không phải 1 câu hỏi duy nhất, mà là
   **chuỗi bước** nối nhau: đọc dữ liệu → trích xuất → suy luận → xuất kết quả. Chia nhỏ
   giúp mỗi bước dễ kiểm soát và gỡ lỗi. Xem `main.py`.

3. **Prompt templating.** Lời nhắc gửi cho AI nằm trong các file `.jinja` (thư mục `prompts/`),
   tách khỏi code Python. Muốn chỉnh cách AI chấm điểm? Sửa
   [`evaluation_criteria.jinja`](prompts/templates/evaluation_criteria.jinja), **không cần đụng
   vào code**.

---

## 5. Bài tập mở rộng (tự nâng cấp)

Làm xong sẽ hiểu sâu hơn nhiều:

1. **Thêm phần "Giải thưởng" (awards).** Tạo `awards.jinja` + model `Award` + gọi thêm trong
   `extract.py`. (Gợi ý: copy y hệt phần `skills`.)
2. **Đổi tiêu chí chấm điểm.** Sửa `evaluation_criteria.jinja` cho hợp vị trí bạn cần tuyển
   (ví dụ tuyển Data thì tăng trọng số kỹ năng Python/SQL).
3. **Chạy hoàn toàn offline bằng Ollama** (không cần API key, không cần mạng): cài
   [Ollama](https://ollama.com), `ollama pull gemma3:1b`, rồi viết lại `llm.py` gọi Ollama
   thay Gemini. Đây chính là hướng "bản gốc" hỗ trợ.
4. **Đọc thêm GitHub của ứng viên** (như bản gốc): nếu CV có link GitHub, gọi GitHub API lấy
   số repo/sao/đóng góp rồi đưa vào phần chấm điểm.
5. **Xuất kết quả ra CSV** để chấm hàng loạt nhiều CV một lúc.

---

## 6. Bản gốc vs bản tutorial này

| | `interviewstreet/hiring-agent` (gốc) | Bản tutorial này |
|---|---|---|
| SDK Gemini | `google-generativeai` (đã ngừng hỗ trợ) | `google-genai` (SDK mới) |
| Model | `gemini-2.0-flash` (đã khai tử 6/2026) | `gemini-flash-latest` (alias, luôn mới) |
| Nhà cung cấp LLM | Ollama **và** Gemini | Chỉ Gemini (đơn giản hóa) |
| Đọc GitHub | Có | ❌ Bỏ (cho gọn) |
| Cache + CSV | Có | ❌ Bỏ (cho gọn) |
| Số file Python | ~10 | 6 |
| Ngôn ngữ | Tiếng Anh | Tiếng Việt, comment kỹ |
| Parse JSON | Tự cắt chuỗi thủ công | Structured output (gọn, ít lỗi) |

---

## Ghi chú công bằng ⚖️

Đây là **công cụ học tập**, không phải hệ thống tuyển dụng thật. Chấm điểm CV bằng AI có
nhiều rủi ro thiên vị — prompt trong `evaluation_system.jinja` đã cố tình yêu cầu model
**bỏ qua** tên, giới tính, trường, GPA, nơi ở. Khi dùng cho việc thật, luôn cần con người
xem lại, đừng để AI tự quyết.

---

*Bản tutorial thuộc kênh **HuyG AI** — dựa trên [interviewstreet/hiring-agent](https://github.com/interviewstreet/hiring-agent) (giấy phép MIT).*
