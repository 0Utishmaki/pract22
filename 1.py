with open("table.csv", mode="r", encoding="utf-8-sig") as file:
    for stroka in file:
        r = stroka.split(",")
        print(" | ".join(r), end='')
