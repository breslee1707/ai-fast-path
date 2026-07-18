"""
evaluate.py — BƯỚC 3 của pipeline: chấm điểm ứng viên.

Đưa toàn bộ CV (dạng text đã chuẩn hoá) + bộ tiêu chí cho Gemini, yêu cầu trả về
điểm từng nhóm KÈM bằng chứng (evidence). "Kèm bằng chứng" chính là điểm mấu chốt:
model không chỉ phun ra con số mà phải giải thích vì sao — nên kết quả kiểm chứng được.

Khác bản gốc: bản này BỎ phần đọc dữ liệu GitHub. Chỉ chấm dựa trên nội dung CV.
"""

import llm
from models import Evaluation
from prompts.template_manager import TemplateManager

_tm = TemplateManager()


def evaluate_resume(cv_text: str) -> Evaluation:
    """Chấm điểm CV. cv_text là văn bản CV đã chuẩn hoá (từ extract.resume_to_text)."""
    system_prompt = _tm.render("evaluation_system")
    user_prompt = _tm.render("evaluation_criteria", text_content=cv_text)
    return llm.ask_json(system_prompt, user_prompt, Evaluation)
