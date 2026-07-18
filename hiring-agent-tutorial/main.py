"""
main.py — Điểm khởi chạy. Nối 3 bước lại thành 1 pipeline hoàn chỉnh.

    python main.py sample/sample_resume.pdf

Luồng tổng quát:
    PDF  ->  text  ->  CV có cấu trúc  ->  chấm điểm  ->  in báo cáo
          (extract)     (extract)          (evaluate)      (main)
"""

import sys
import os

# Windows thường dùng bảng mã cp1252, in tiếng Việt ra console sẽ lỗi UnicodeEncodeError.
# 2 dòng này ép output về UTF-8 để in tiếng Việt bình thường. (Python 3.7+)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

import extract
import evaluate
from models import CATEGORY_MAX, MAX_BONUS

# Tên hiển thị đẹp cho từng nhóm điểm.
CATEGORY_LABELS = {
    "open_source": "🌐 Mã nguồn mở",
    "self_projects": "🚀 Dự án cá nhân",
    "production": "🏢 Kinh nghiệm đi làm",
    "technical_skills": "💻 Kỹ năng kỹ thuật",
}


def print_report(resume, evaluation):
    """In báo cáo chấm điểm ra màn hình, dạng dễ đọc."""
    name = "Ứng viên"
    if resume.basics and resume.basics.name:
        name = resume.basics.name

    print("\n" + "=" * 60)
    print(f"📊 KẾT QUẢ ĐÁNH GIÁ CV: {name}")
    print("=" * 60)

    # Cộng điểm các nhóm, LUÔN chặn trần theo CATEGORY_MAX (không tin 'max' do LLM điền).
    total = 0.0
    scores = evaluation.scores.model_dump()
    print("\n📈 ĐIỂM TỪNG NHÓM:")
    for key, label in CATEGORY_LABELS.items():
        data = scores[key]
        capped = min(data["score"], CATEGORY_MAX[key])
        total += capped
        print(f"\n{label}: {capped:.0f}/{CATEGORY_MAX[key]}")
        print(f"   Bằng chứng: {data['evidence']}")

    # Điểm thưởng (chặn trần 20) và điểm trừ.
    bonus = min(evaluation.bonus_points.total, MAX_BONUS)
    deduction = max(evaluation.deductions.total, 0)
    total = total + bonus - deduction

    if bonus > 0:
        print(f"\n⭐ ĐIỂM THƯỞNG: +{bonus:.0f}")
        print(f"   {evaluation.bonus_points.breakdown}")
    if deduction > 0:
        print(f"\n⚠️  ĐIỂM TRỪ: -{deduction:.0f}")
        print(f"   {evaluation.deductions.reasons}")

    print("\n" + "-" * 60)
    print(f"🎯 TỔNG ĐIỂM: {total:.1f}/100")
    print("-" * 60)

    print("\n✅ ĐIỂM MẠNH:")
    for i, s in enumerate(evaluation.key_strengths, 1):
        print(f"  {i}. {s}")

    print("\n🔧 CẦN CẢI THIỆN:")
    for i, a in enumerate(evaluation.areas_for_improvement, 1):
        print(f"  {i}. {a}")
    print("=" * 60 + "\n")


def main(pdf_path: str):
    if not os.path.exists(pdf_path):
        raise SystemExit(f"❌ Không tìm thấy file: {pdf_path}")

    print(f"📄 Đang đọc PDF: {pdf_path}")
    cv_text = extract.pdf_to_text(pdf_path)
    print(f"   -> lấy được {len(cv_text)} ký tự văn bản.\n")

    print("🤖 Trích xuất CV bằng Gemini (structured output):")
    resume = extract.extract_resume(cv_text)

    print("\n🧮 Đang chấm điểm ứng viên...")
    cv_clean = extract.resume_to_text(resume)
    evaluation = evaluate.evaluate_resume(cv_clean)

    print_report(resume, evaluation)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Cách dùng: python main.py <đường_dẫn_CV.pdf>")
        print("Ví dụ:     python main.py sample/sample_resume.pdf")
        sys.exit(1)
    main(sys.argv[1])
