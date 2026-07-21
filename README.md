# AI Fast Path ⚡

**Con đường ngắn nhất để bắt đầu *làm* AI thật — dành cho người mới.**

Đây là bộ sưu tập các project AI nhỏ gọn, mỗi project **chạy được ngay**: clone về,
cắm API key (đa số dùng key **miễn phí**) vào file `.env`, chạy một lệnh là ra kết quả
thật. Không lý thuyết suông — mỗi project là một thứ chạy được để bạn nghịch, sửa và hiểu.

Repo này được **cập nhật dần theo thời gian** — mỗi lần mình thêm một project AI mới
(AI agent, RAG, fine-tune, edge AI, xử lý ảnh/giọng nói...). Bạn **không cần** chạy cả
repo; chỉ vào đúng folder của thứ bạn muốn học là đủ.

## Triết lý

> **Clone → cắm key → chạy → sửa → hiểu.**
> Học AI nhanh nhất bằng cách chạy được một thứ thật, rồi tự tay chỉnh nó.

- Mỗi folder = **1 project độc lập**, có `README.md` riêng chỉ từng bước.
- Cố tình giữ **nhỏ gọn**, chạy được cả trên máy yếu.
- Code có **comment kỹ bằng tiếng Việt**, đọc là hiểu.
- Ưu tiên **API/model miễn phí** để không tốn tiền khi học.

## Có gì bên trong

| Folder | Bạn học được gì | Cần key? |
|--------|-----------------|----------|
| [`hiring-agent-tutorial`](hiring-agent-tutorial) | Tự build "AI chấm điểm CV": đọc PDF → trích xuất thông tin có cấu trúc → LLM chấm điểm theo tiêu chí, kèm bằng chứng | Gemini (miễn phí) |
| [`claude-code-agent-skill-pattern`](claude-code-agent-skill-pattern) | Kiến trúc **Command → Agent → Skill** của Claude Code: agent bị giới hạn tool nghiêm ngặt, phải gọi đúng skill mới lấy được dữ liệu — copy `.claude/` là dùng được, demo bằng thẻ thời tiết Hà Nội/TP.HCM/Đà Nẵng | Không cần |

> Danh sách sẽ dài thêm — theo dõi repo để nhận project mới.

## Chạy một project trong 4 bước

Mỗi folder có README riêng với hướng dẫn chi tiết, nhưng công thức chung luôn là:

```bash
# 1) Clone repo và vào folder project bạn muốn học
git clone https://github.com/breslee1707/ai-fast-path
cd ai-fast-path/hiring-agent-tutorial

# 2) Tạo môi trường ảo + cài thư viện
python -m venv .venv
.venv\Scripts\activate          # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt

# 3) Cắm key: copy file mẫu rồi điền API key của bạn vào .env
copy .env.example .env          # Windows  (Mac/Linux: cp .env.example .env)

# 4) Chạy
python main.py sample/sample_resume.pdf
```

Lệnh chạy cụ thể ở mỗi project có thể khác chút — luôn đọc `README.md` trong folder đó
(chỉ rõ lấy key ở đâu và chạy lệnh nào).

## Dành cho ai?

Người mới học AI, biết chút Python, muốn **làm ra sản phẩm chạy được** thay vì chỉ đọc
lý thuyết. Không cần GPU, không cần trả phí — bắt đầu được ngay hôm nay.

---

*Bởi **HuyG AI** — Lê Ngọc Gia Huy. Kênh video tech tiếng Việt về AI/ML.
Code trong đây là code thật dùng trong các video của kênh.*
