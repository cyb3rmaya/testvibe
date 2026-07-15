"""채팅 서비스를 외부에 제공합니다.

외부 코드는 세부 파일 경로 대신 ``from app.services import ...`` 형태로 사용합니다.
"""

# chat_service.py의 함수를 services 패키지에서 바로 쓸 수 있게 가져옵니다.
from .chat_service import create_chat_message, create_mock_answer, validate_prompt

# 외부에 공개할 함수 이름을 명시합니다.
__all__ = ["create_chat_message", "create_mock_answer", "validate_prompt"]
