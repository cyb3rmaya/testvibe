
"""콘솔 화면과 채팅 서비스 사이를 연결하는 프로그램의 시작 파일입니다."""

# 요청 데이터 객체를 만들기 위해 모델 패키지에서 클래스를 가져옵니다.
from app.models import RequestChatMessage
# 실제 응답 생성은 서비스 계층에 맡기므로 해당 함수를 가져옵니다.
from app.services import create_chat_message


# 사용자가 이 문자열을 입력하면 채팅을 끝냅니다.
QUIT_COMMANDS = {"q", "quit"}


def main() -> None:
    """입력 → 서비스 호출 → 출력 과정을 사용자가 종료할 때까지 반복합니다."""
    # 프로그램을 시작할 때 사용 가능한 종료 명령을 알려 줍니다.
    print("가상 채팅 프로그램입니다. 종료하려면 q 또는 quit를 입력하세요.")

    # 종료 명령을 받거나 입력이 중단되기 전까지 계속 대화합니다.
    while True:
        try:
            # input()은 사용자 입력을 문자열로 받아 prompt 변수에 저장합니다.
            prompt = input("메시지: ")
        except (EOFError, KeyboardInterrupt):
            # Ctrl+C 또는 입력 스트림 종료 시 오류 메시지 대신 종료 안내를 출력합니다.
            print("\n채팅을 종료합니다.")
            break

        # 공백을 제거하고 소문자로 바꾼 뒤 종료 명령인지 비교합니다.
        if prompt.strip().lower() in QUIT_COMMANDS:
            print("채팅을 종료합니다. 이용해 주셔서 감사합니다.")
            break

        try:
            # 콘솔 입력을 서비스가 이해하는 요청 객체로 바꿉니다.
            request = RequestChatMessage(prompt=prompt, user="guest")
            # 검증과 답변 생성은 서비스 함수가 담당합니다.
            response = create_chat_message(request)
        except ValueError as error:
            # 빈 메시지처럼 사용자가 수정할 수 있는 입력 오류만 처리합니다.
            print(f"오류: {error}")
            # 오류가 나도 프로그램을 끝내지 않고 다음 입력을 받습니다.
            continue

        # 응답 객체에 담긴 모델명, 상태, 답변을 한 줄로 보여 줍니다.
        print(f"응답 [{response.model} | {response.msg}]: {response.answer}")


if __name__ == "__main__":
    # 이 파일을 직접 실행했을 때만 main 함수를 시작합니다.
    # 다른 파일에서 import할 때는 자동 실행되지 않습니다.
    main()
