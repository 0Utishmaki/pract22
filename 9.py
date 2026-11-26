f1 = input("Имя исходного файла: ")
enc = input("Новая кодировка: ")
sep1 = input("Старый разделитель: ")
sep2 = input("Новый разделитель: ")
f2 = input("Имя нового файла: ")
with open(f1, mode="r", encoding="utf-8-sig") as file1:
    with open(f2, mode="w", encoding=enc) as file2:
        for line in file1:
            r = line.split(sep1)
            file2.write(sep2.join(r))
print("Файл перезаписан")
