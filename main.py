from model import input_check, age_check
from view import print_main_menu, print_accaunt_menu, print_pay_menu, adult_menu, child_menu, print_greeting
from controller import check_password, check_user, login, registration

def main():
    print_greeting()
    print_main_menu()
    while True:
        action = input_check()
        if action == 0:
            break
        elif action == 1:
            while True:
                print_accaunt_menu()
                action = input_check()
                if action == 0:
                    break
                elif action == 1:
                    print(registration())
main()

