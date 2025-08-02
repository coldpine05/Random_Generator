
import subprocess
import os
import sys

def run_script(script_name):
    # 현재 실행 파일 또는 스크립트 기준 디렉터리 얻기
    if hasattr(sys, '_MEIPASS'):
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))

    script_path = os.path.join(base_dir, script_name)
    subprocess.run(['python', script_path], shell=True)

def main():
    while True:
        print("\n실행할 작업을 선택하세요:")
        print("1. Rundice 실행")
        print("2. RunGenerator 실행")
        print("3. 종료")

        choice = input("번호 입력: ")

        if choice == '1':
            run_script('dice.py')
        elif choice == '2':
            run_script('Random_generator.py')
        elif choice == '3':
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 다시 시도하세요.")

if __name__ == "__main__":
    main()
