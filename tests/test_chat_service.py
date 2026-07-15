"""채팅 서비스 단위 테스트입니다.

각 테스트 함수는 서비스의 한 가지 동작만 확인합니다.
"""

# pytest는 예외 발생 여부와 여러 입력값을 간단히 검사하도록 돕는 테스트 도구입니다.
import pytest

# 테스트할 요청 모델과 서비스 함수를 가져옵니다.
from app.models import RequestChatMessage
from app.services import create_chat_message, validate_prompt


def test_create_chat_message_returns_successful_response() -> None:
    """일반 메시지를 보내면 성공 상태와 기본 응답이 반환되는지 확인합니다."""
    # 서비스가 받을 요청 데이터를 준비하고, 실제 서비스 함수를 호출합니다.
    response = create_chat_message(RequestChatMessage(prompt="오늘 기분은 어때?", user="tester"))

    # 응답 상태, 모델명, 답변에 원래 질문이 포함됐는지 차례로 확인합니다.
    assert response.msg == "OK"
    assert response.model == "mock-chat-model-v1"
    assert "오늘 기분은 어때?" in response.answer


def test_greeting_returns_greeting_answer() -> None:
    """앞뒤 공백이 있는 인사도 인사 응답으로 처리되는지 확인합니다."""
    response = create_chat_message(RequestChatMessage(prompt="  안녕하세요  ", user="tester"))

    # 인사 응답에는 '안녕하세요'가 들어 있어야 합니다.
    assert "안녕하세요" in response.answer


def test_help_returns_usage_information() -> None:
    """help 입력이 종료 방법을 포함한 도움말을 반환하는지 확인합니다."""
    response = create_chat_message(RequestChatMessage(prompt="help", user="tester"))

    # 도움말에는 사용자가 알아야 할 종료 명령을 포함해야 합니다.
    assert "q 또는 quit" in response.answer


# 같은 테스트를 빈 문자열, 공백, 탭·줄바꿈 세 입력에 반복 적용합니다.
@pytest.mark.parametrize("prompt", ["", "   ", "\t\n"])
def test_empty_prompt_raises_value_error(prompt: str) -> None:
    """내용이 없는 입력은 ValueError를 발생시키는지 확인합니다."""
    # with 블록 안에서 지정한 예외와 메시지가 발생해야 테스트가 통과합니다.
    with pytest.raises(ValueError, match="메시지를 비워 둘 수 없습니다"):
        validate_prompt(prompt)
