"""
models.py — Định nghĩa "hình dạng dữ liệu" bằng Pydantic.

Đây là phần QUAN TRỌNG NHẤT để hiểu một AI project kiểu này.
Ý tưởng: LLM trả về chữ (text), nhưng ta muốn dữ liệu có CẤU TRÚC (structured).
Ta khai báo trước "dữ liệu phải trông như thế này" bằng Pydantic, rồi bắt Gemini
trả JSON đúng đúng khuôn đó (gọi là "structured output" / "JSON mode").

=> Không phải tự tay parse chuỗi, không đoán mò, ít bug. Model buộc phải điền
   đúng các trường mình cần.

File này gồm 2 nhóm schema:
  1) Schema CV        — kết quả bước TRÍCH XUẤT (extract.py)
  2) Schema Chấm điểm — kết quả bước CHẤM ĐIỂM (evaluate.py)
"""

from typing import List, Optional
from pydantic import BaseModel, Field


# ======================================================================
# 1) SCHEMA CV — rút gọn từ chuẩn "JSON Resume" (jsonresume.org)
#    Mỗi class = một khối thông tin trong CV. Optional = có thể thiếu.
# ======================================================================


class Basics(BaseModel):
    """Thông tin cơ bản của ứng viên."""

    name: Optional[str] = Field(default=None, description="Họ tên đầy đủ")
    email: Optional[str] = Field(default=None, description="Email")
    phone: Optional[str] = Field(default=None, description="Số điện thoại")
    location: Optional[str] = Field(default=None, description="Thành phố / nơi ở")
    summary: Optional[str] = Field(default=None, description="Giới thiệu bản thân")


class Work(BaseModel):
    """Một dòng kinh nghiệm làm việc."""

    company: Optional[str] = Field(default=None, description="Tên công ty")
    position: Optional[str] = Field(default=None, description="Chức danh")
    startDate: Optional[str] = Field(default=None, description="Ngày bắt đầu (YYYY-MM)")
    endDate: Optional[str] = Field(default=None, description="Ngày kết thúc hoặc 'Hiện tại'")
    summary: Optional[str] = Field(default=None, description="Mô tả công việc / thành tựu")


class Education(BaseModel):
    """Một dòng học vấn."""

    institution: Optional[str] = Field(default=None, description="Tên trường")
    area: Optional[str] = Field(default=None, description="Ngành học")
    studyType: Optional[str] = Field(default=None, description="Bậc học (Cử nhân, Thạc sĩ...)")
    startDate: Optional[str] = Field(default=None, description="Ngày bắt đầu")
    endDate: Optional[str] = Field(default=None, description="Ngày kết thúc")


class Skill(BaseModel):
    """Một nhóm kỹ năng, ví dụ nhóm 'Ngôn ngữ lập trình'."""

    name: Optional[str] = Field(default=None, description="Tên nhóm kỹ năng")
    keywords: Optional[List[str]] = Field(default=None, description="Các kỹ năng cụ thể")


class Project(BaseModel):
    """Một dự án cá nhân / đồ án."""

    name: Optional[str] = Field(default=None, description="Tên dự án")
    description: Optional[str] = Field(default=None, description="Mô tả dự án")
    url: Optional[str] = Field(default=None, description="Link (GitHub / demo) nếu có")
    technologies: Optional[List[str]] = Field(default=None, description="Công nghệ dùng")


class Resume(BaseModel):
    """CV hoàn chỉnh — gom tất cả các phần lại sau khi trích xuất xong."""

    basics: Optional[Basics] = None
    work: Optional[List[Work]] = None
    education: Optional[List[Education]] = None
    skills: Optional[List[Skill]] = None
    projects: Optional[List[Project]] = None


# ======================================================================
# 2) SCHEMA CHẤM ĐIỂM — kết quả của bước đánh giá ứng viên
#    Giữ 4 nhóm điểm giống bản gốc hiring-agent (tổng tối đa 100),
#    cộng điểm thưởng và trừ điểm.
# ======================================================================


class CategoryScore(BaseModel):
    """Điểm của MỘT nhóm tiêu chí, kèm bằng chứng để giải thích được."""

    score: float = Field(description="Điểm đạt được ở nhóm này")
    max: int = Field(description="Điểm tối đa của nhóm này")
    evidence: str = Field(description="Bằng chứng/lý do chấm mức điểm này (tiếng Việt)")


class Scores(BaseModel):
    """4 nhóm tiêu chí. Điểm tối đa: 35 + 30 + 25 + 10 = 100."""

    open_source: CategoryScore = Field(description="Đóng góp mã nguồn mở (tối đa 35)")
    self_projects: CategoryScore = Field(description="Dự án cá nhân (tối đa 30)")
    production: CategoryScore = Field(description="Kinh nghiệm thực chiến/đi làm (tối đa 25)")
    technical_skills: CategoryScore = Field(description="Kỹ năng kỹ thuật (tối đa 10)")


class BonusPoints(BaseModel):
    total: float = Field(description="Tổng điểm thưởng (0-20)")
    breakdown: str = Field(description="Giải thích điểm thưởng")


class Deductions(BaseModel):
    total: float = Field(description="Tổng điểm bị trừ (ghi số dương)")
    reasons: str = Field(description="Lý do bị trừ điểm")


class Evaluation(BaseModel):
    """Toàn bộ kết quả chấm điểm mà Gemini phải trả về."""

    scores: Scores
    bonus_points: BonusPoints
    deductions: Deductions
    key_strengths: List[str] = Field(description="1-5 điểm mạnh nổi bật")
    areas_for_improvement: List[str] = Field(description="1-3 điểm cần cải thiện")


# Điểm tối đa từng nhóm — dùng ở main.py để "chặn trần" điểm, KHÔNG tin tuyệt đối
# vào con số 'max' do LLM tự điền (LLM đôi khi bịa lệch).
CATEGORY_MAX = {
    "open_source": 35,
    "self_projects": 30,
    "production": 25,
    "technical_skills": 10,
}
MAX_BONUS = 20
