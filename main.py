adult_menu = [{"Трюфельная Четыре Сыра": 499},
              {"Диавола Пиканте": 349},
              {'Диавола Пиканте': 499},
              {"Морская с креветками": 549},
              {"Грибная с трюфельным кремом": 399},
              {"Брускетта сет": 199},
              {"Салат Капрезе с песто": 149}]

child_menu = [{"Веселая Маргарита": 299},
              {"Цыпленок Сырник": 499},
              {"Пицца 4 пирата": 599},
              {"Воппер обычный": 299},
              {"Воппер 4 сыра": 399}]
def age_check(age):
    if age >= 12:
        return True
    else:
        return False

def menu():
    users = {}
    print("Здравствуйте! Выберите действие:"
          "\n[0] Выход" 
          "\n[1] Список людей" 
          "\n[2] Меню" 
          "\n[3] Оплата"
    )
    while True:
        answer = input("Действие: ")
        if answer == "0":
            break
        elif answer == "1":
            print("\nСписок людей: "
          "\n[0] назад" 
          "\n[1] добавить человека" 
          "\n[2] список" 
          "\n[3] Очистить список"
    )
            while True:
                answer = input("Действие: ")
                if answer == "0":
                    break
                elif answer == "1":
                    name = input("Введите имя: ")
                    age = int(input("Введите возраст: "))

                    users[name] = age
                elif answer == "2":
                    print(users)
                elif answer == "3":
                    users = {}
        elif answer == "2":
            if users != {}:
                if age_check(age):
                    print(adult_menu)
                else:
                    print(child_menu)


            else:
                print("Вы не добавили не одного человека в семью, у вас пустая семья?")




def main():
    menu()
main()