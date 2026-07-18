"""
llm.py — Nơi DUY NHẤT gọi tới Gemini.

Toàn bộ project chỉ có 1 hàm để nói chuyện với AI: ask_json().
Gom hết vào 1 chỗ giúp newbie dễ hiểu "AI được gọi ở đâu" và dễ đổi nhà cung cấp
sau này (ví dụ đổi sang Ollama chạy local — xem bài tập trong README).

Điểm hay nhất ở đây: STRUCTURED OUTPUT.
Ta đưa cho Gemini một "khuôn" Pydantic (response_schema) và bảo nó
"trả JSON đúng khuôn này". Gemini tự đảm bảo output là JSON hợp lệ,
nên ta KHÔNG phải tự cắt chuỗi / vá lỗi JSON như cách làm cũ.
"""

from google import genai
from google.genai import types

import config

# Tạo client 1 lần rồi dùng lại. Khởi tạo "lazy" (chỉ tạo ở lần gọi AI đầu tiên)
# để các bước không cần AI — như đọc PDF — vẫn chạy được dù chưa có API key.
_client = None


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client(api_key=config.require_api_key())
    return _client


def ask_json(system_prompt: str, user_prompt: str, schema):
    """
    Gửi 1 câu hỏi cho Gemini và nhận về dữ liệu ĐÚNG KHUÔN `schema`.

    Tham số:
        system_prompt: "vai trò / luật chơi" cho model (ví dụ: 'Bạn là nhà tuyển dụng...').
        user_prompt:   nội dung cụ thể cần xử lý (ví dụ: text của CV).
        schema:        một class Pydantic, HOẶC list[PydanticModel], mô tả output.

    Trả về:
        Một object Pydantic (hoặc list object) đã được điền dữ liệu.
    """
    response = _get_client().models.generate_content(
        model=config.MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=config.TEMPERATURE,
            # 2 dòng này là "công tắc" bật chế độ JSON có cấu trúc:
            response_mime_type="application/json",
            response_schema=schema,
        ),
    )

    # google-genai tự parse JSON thành object Pydantic, nằm ở response.parsed.
    # Phòng hờ: nếu vì lý do nào đó parsed rỗng, ta tự parse từ text.
    if response.parsed is not None:
        return response.parsed

    import json

    data = json.loads(response.text)
    if isinstance(data, list):
        item_model = schema.__args__[0]  # trường hợp schema = list[Model]
        return [item_model(**x) for x in data]
    return schema(**data)
