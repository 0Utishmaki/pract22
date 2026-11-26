n = int(input("Количество контактов: "))
# режим записи+перем для работы с файлом
with open("contacts.csv", mode="w", encoding="utf-8") as file:
    file.write("name contact\n")#запись в  файл, перенос на новую строку
    for i in range(n):#счетчик текущего шага
        print(f"\nКонтакт №{i + 1}")#контакт №123...n
        n = input("Введите имя контакта: ")
        c = input("Введите контакт: ")
        file.write(f"{n};{c}\n")
print("\nКонтакты  сохранены в contacts.csv")
