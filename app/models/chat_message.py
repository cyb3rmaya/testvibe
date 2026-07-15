"""채팅 요청, 응답 및 이력의 데이터 형태를 정의합니다.

dataclass는 데이터를 담는 클래스를 간단히 만들 수 있게 해 줍니다.
"""

# @dataclass 데코레이터를 사용하기 위해 가져옵니다.
from dataclasses import dataclass
# 대화가 만들어진 시각을 표현할 때 사용할 자료형입니다.
from datetime import datetime


@dataclass
class RequestChatMessage:
    """사용자가 보낸 채팅 요청입니다.

    dataclass가 자동으로 생성자를 만들어 주므로
    RequestChatMessage(prompt="안녕", user="guest")처럼 만들 수 있습니다.
    """

    # 사용자가 입력한 원본 질문 또는 메시지입니다.
    prompt: str
    # 메시지를 보낸 사용자를 구분하기 위한 ID입니다.
    user: str
    # 답변을 만들 때 참고할 말투 옵션이며, 입력하지 않으면 기본값을 사용합니다.
    method: str = "친절하게"


@dataclass
class ResponseChatMessage:
    """채팅 서비스가 생성한 응답입니다."""

    # 사용자에게 보여 줄 답변 문장입니다.
    answer: str
    # 어떤 모델 또는 응답 생성기가 답변했는지 나타냅니다.
    model: str
    # 처리 결과 상태이며, 성공한 경우 기본값 OK를 사용합니다.
    msg: str = "OK"


@dataclass
class ChatHistory:
    """향후 대화 저장 기능에서 사용할 대화 이력입니다.

    현재 MVP에서는 저장하지 않지만, 이후 JSON 또는 DB 저장 기능에 사용할 수 있습니다.
    """

    # 대화를 남긴 사용자 ID입니다.
    user: str
    # 사용자가 보낸 메시지입니다.
    prompt: str
    # 서비스가 생성한 답변입니다.
    answer: str
    # 이 대화가 생성된 날짜와 시간입니다.
    created_at: datetime
