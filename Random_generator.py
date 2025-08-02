import os

import sys

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

import random
import string

def load_list(filename):
    with open(resource_path(filename), 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

def generate_family_prefix(name):
    family_names = load_list('data/family_names.txt')
    family = random.choice(family_names)
    prefix_style = random.choice([
        f"{family} 가문 {name}",
        f"{family}의 {name}",
        f"{family} 집안의 {name}",
        f"{family}에서 온 {name}",
        f"{family} 혈통의 {name}",
        f"{family} 계승자 {name}",
        f"{family} 방계의 {name}",
        f"{family} 제단의 {name}",
        f"{family} 교회의 {name}",
        f"{family} 신전의 {name}",
        f"{family} 종파 소속 {name}",
        f"{family} 무덤에서 깨어난 {name}",
        f"{family}의 계약자 {name}",
        f"{family} 학살자 {name}",
        f"{family}의 용병 {name}",
        f"{family} 파괴자 {name}",
        f"{family}의 수치 {name}",
        f"{family}의 망나니 {name}",
        f"{family}의 저주받은 자 {name}",
        f"{family}(을)를 저주하는 자 {name}",
        f"{family}로부터 저주받은 자 {name}",
        f"{family}의 배신자 {name}",
])
    return prefix_style

def generate_name(length=6):
    return ''.join(random.choices(string.ascii_letters, k=length))

def pretty_gold():
    # 균등 구간 선택
    tier = random.choice([1, 2, 3, 4, 5])

    if tier == 1:
        raw = random.randint(1, 9_999)
        rounded = round(raw, -2)
    elif tier == 2:
        raw = random.randint(10_000, 99_999)
        rounded = round(raw, -3)
    elif tier == 3:
        raw = random.randint(100_000, 999_999)
        rounded = round(raw, -4)
    elif tier == 4:
        raw = random.randint(1_000_000, 2_999_999)
        rounded = round(raw, -5)
    else:
        raw = random.randint(3_000_000, 5_000_000)
        rounded = round(raw, -5)

    if rounded >= 1_000_000:
        korean_unit = f"{rounded // 10_000:,}만"
    elif rounded >= 10_000:
        korean_unit = f"{rounded // 10_000}만"
    else:
        korean_unit = f"{rounded}"

    return f"{rounded:,} G ({korean_unit} G)"


def generate_ability_scores(level):
    abilities = ['근력', '건강', '민첩', '지능', '매력']
    points = 20
    stats = {key: 5 for key in abilities}

    while points > 0:
        target = random.choice(abilities)
        if stats[target] < 12:
            stats[target] += 1
            points -= 1

    for lv in range(2, level + 1):
        if lv % 2 == 0:
            for _ in range(2):
                target = random.choice(abilities)
                if stats[target] < 20:
                    stats[target] += 1

    return stats

# 파일 목록
files = {
    '종족': 'data/species.txt',
    '고향': 'data/hometown.txt',
    '출신': 'data/ancestry.txt',
    '직업': 'data/work.txt',
    '직업 태그': 'data/work_tags.txt',
    '선호/불호': 'data/likes_and_dislikes.txt',
}

# 텍스트 데이터 불러오기
species_list = load_list(files['종족'])
hometown_list = load_list(files['고향'])
ancestry_list = load_list(files['출신'])
work_list = load_list(files['직업'])
tag_list = load_list(files['직업 태그'])

if random.random() < 0.5:
    species = f"{random.choice(species_list)}"
else:
    species = f"{random.choice(species_list)} / {random.choice(species_list)}"

# 모든 txt에서 선호/불호 뽑기
data_dir = 'data'
all_txt_files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.txt') and os.path.isfile(os.path.join(data_dir, f))]
all_lines = []
for file in all_txt_files:
    with open(resource_path(file), 'r', encoding='utf-8') as f:
        all_lines.extend([line.strip() for line in f if line.strip()])
likes_dislikes_list = all_lines

# 캐릭터 생성
level = random.randint(1, 20)
ability_scores = generate_ability_scores(level)

character = {
    '이름': generate_family_prefix(generate_name()),
    '종족': species,
    '직업': f"{random.choice(tag_list)} {random.choice(work_list)}",
    '레벨': level,
    '능력치': ability_scores,
    '고향': random.choice(hometown_list),
    '출신': random.choice(ancestry_list),
    '선호': random.choice(likes_dislikes_list),
    '불호': random.choice(likes_dislikes_list),
    '고용비': pretty_gold(),
}

# 출력 구성
output_lines = []
for key, value in character.items():
    if key == '종족':
        output_lines.append(f"{key}: {value}")  # [] 유지
    elif key == '능력치':
        output_lines.append("능력치:")
        for stat, val in value.items():
            output_lines.append(f"  - {stat}: {val}")
    else:
        clean_value = value.replace('[', '').replace(']', '') if isinstance(value, str) else value
        output_lines.append(f"{key}: {clean_value}")
    # 키 순서 기반으로 공백 줄 삽입
    if key in ['종족', '능력치', '출신', '불호']:
        output_lines.append("")  # 해당 항목 이후 줄 바꿈
output_text = '\n'.join(output_lines)

# chara 폴더 생성
os.makedirs(resource_path('chara'), exist_ok=True)

# 파일 저장
file_safe_name = character['이름']
filename = resource_path(f"chara/{file_safe_name}_{random.randint(1000,9999)}.txt")
with open(filename, 'w', encoding='utf-8') as f:
    f.write(output_text)

# 콘솔 출력
print(f"랜덤 캐릭터 생성 완료! => {filename}")
print("\n--- 캐릭터 내용 ---\n")
print(output_text)
input("\n*엔터를 누르면 창이 닫힙니다.*")
