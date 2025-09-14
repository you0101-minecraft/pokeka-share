import random
with open("15mai.txt", "r", encoding="utf-8") as cards:
    cards = [line.strip() for line in cards.readlines()[:15]]
print(cards)
tehuda = []
sikou = 10000
clearM = 0
clearO = 0
for i in range(sikou):
    gets = []
    lines = cards.copy()

    random.shuffle(lines)
    get = lines.pop(0)
    if get == "ボール":
        if "ポケモン" in lines:
            lines.remove("ポケモン")
        random.shuffle(lines)
    elif get == "器":
        for _ in range(2):
            if "エネルギー" in lines:
                lines.remove("エネルギー")
        random.shuffle(lines)
    elif get == "プライム":
        clearM += 1
        continue
    skip_loop = False
    for _ in range(3):
        if lines: 
            oget = lines.pop(0)
            gets.append(oget)
    for get in gets:
        if get == "ボール":
            if "ポケモン" in lines:
                lines.remove("ポケモン")
            random.shuffle(lines)
        elif get == "器":
            for _ in range(2):
                if "エネルギー" in lines:
                    lines.remove("エネルギー")
            random.shuffle(lines)
        elif get == "プライム":
            clearM += 1
            skip_loop = True
            break
    if skip_loop:
        continue

#オーリム博士の気迫→緑の舞
for i in range(sikou):
    gets = []
    lines = cards.copy()

    random.shuffle(lines)
    skip_loop = False
    for _ in range(3):
        oget = lines.pop(0)
        gets.append(oget) 
    for get in gets:
        if get == "ボール":
            if "ポケモン" in lines:
                lines.remove("ポケモン")
            random.shuffle(lines)
        elif get == "器":
            for _ in range(2):
                if "エネルギー" in lines:
                    lines.remove("エネルギー")
            random.shuffle(lines)
        elif get == "プライム":
            clearO += 1
            skip_loop = True
            break
    if skip_loop:
        continue
    if lines:
        get = lines.pop(0)
    if get == "ボール":
        if "ポケモン" in lines:
            lines.remove("ポケモン")
        random.shuffle(lines)
    elif get == "器":
        for _ in range(2):
            if "エネルギー" in lines:
                lines.remove("エネルギー")
        random.shuffle(lines)
    elif get == "プライム":
        clearO += 1
        continue

print(f"試行回数:{sikou}回")
print(f"緑の舞→オーリム博士でプライムを引けた確率:{clearM/sikou*100}%")
print(f"オーリム博士→緑の舞でプライムを引けた確率:{clearO/sikou*100}%")