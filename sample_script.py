
# --- Problem 1: 함수 정의 예제 ---

def helloworld():
    """'hello world'를 출력하는 함수"""
    print('hello world')

def function1():
    """함수의 시작과 끝을 알리는 함수"""
    print('  function start')
    print('  function end')

# --- Problem 2: 메인 실행 코드 ---

if __name__ == "__main__":
    # 1. Hello World 실행
    print("# helloworld")
    helloworld()

    # 2. 반복문과 조건문 예제 (이미지 중간 내용)
    print('\n# loop and condition start')
    for i in range(10):
        if i > 5:
            print('i = %d > 5' % i)
        elif i < 5:
            print('i = %d < 5' % i)
        else:
            print('i = %d = 5' % i)
    print('end')

    # 3. 함수 호출 예제
    print('\n# function call')
    print('script start')
    function1()
    print('script end')

    # 4. 사용자 입력 및 서식 출력 (이미지 하단 Problem 2)
    print('\n# user input profile')
    name = input("What is your name? ")
    age = int(input("How old are you? "))
    grade = float(input("What is your grade point average? "))

    print('Your name is %s' % name)
    print('Your age is %d' % age)
    print('Your grade is %.1f' % grade)
