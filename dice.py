import random
import time

# ANSI 색상 코드
RED = "\033[31m"
BLUE = "\033[34m"
RESET = "\033[0m"

def roll_2d6(color_name, color_code):
    print(f"{color_code}{color_name} 주사위 굴림...{RESET}")
    time.sleep(0.5)
    die1 = random.randint(1, 6)
    print(f"  첫 번째 주사위: {color_code}{die1}{RESET}")
    time.sleep(0.5)
    die2 = random.randint(1, 6)
    print(f"  두 번째 주사위: {color_code}{die2}{RESET}")
    time.sleep(0.5)
    total = die1 + die2
    print(f"{color_code}{color_name} 주사위 결과: {die1} + {die2} = {total}{RESET}\n")
    return total

def level_diff_bonus(level1, level2):
    diff = abs(level1 - level2)
    if diff >= 6:
        return 3
    elif diff >= 4:
        return 2
    elif diff >= 2:
        return 1
    else:
        return 0


def get_level_input(color_name, color_code):
    while True:
        try:
            value = int(input(f"{color_code}{color_name} 캐릭터 레벨 입력: {RESET}"))
            return value
        except ValueError:
            print(f"{color_code}숫자를 입력하세요!{RESET}")

def main():
    level_red = get_level_input("Red", RED)
    level_blue = get_level_input("Blue", BLUE)

    input("엔터를 누르면 주사위 두 번 굴립니다...")

    red_roll = roll_2d6("Red", RED)
    blue_roll = roll_2d6("Blue", BLUE)

    bonus = level_diff_bonus(level_red, level_blue)
    print(f"레벨 차이 보너스: {bonus}")

    if level_red > level_blue:
        red_total = red_roll + bonus
        blue_total = blue_roll
    elif level_blue > level_red:
        blue_total = blue_roll + bonus
        red_total = red_roll
    else:
        red_total = red_roll
        blue_total = blue_roll

    print(f"최종 결과:")
    print(f"{RED}Red: {red_roll} + 보너스 {red_total - red_roll} = {red_total}{RESET}")
    print(f"{BLUE}Blue: {blue_roll} + 보너스 {blue_total - blue_roll} = {blue_total}{RESET}")

    if red_total > blue_total:
        print(f"{RED}승리: Red 캐릭터{RESET}")
    elif blue_total > red_total:
        print(f"{BLUE}승리: Blue 캐릭터{RESET}")
    else:
        print("무승부!")

    input("\n엔터를 눌러 종료합니다...")

if __name__ == "__main__":
    main()
