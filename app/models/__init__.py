"""채팅 데이터 모델을 외부에 제공합니다.

외부 코드는 세부 파일 경로 대신 ``from app.models import ...`` 형태로 사용합니다.
"""

# chat_message.py에 정의한 모델을 models 패키지의 공개 이름으로 가져옵니다.
from .chat_message import ChatHistory, RequestChatMessage, ResponseChatMessage

# 별표 import가 사용될 때 외부에 공개할 이름만 명시합니다.
__all__ = ["ChatHistory", "RequestChatMessage", "ResponseChatMessage"]
