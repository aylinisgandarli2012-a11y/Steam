from game import Game
from library import Library
from ai_help import ask_ai_recommendation
from data import load_users, save_users, load_games, save_games


def main():
    library = Library()
    load_games(library)
    users_db = load_users()

    def print_steam_banner():
        BLUE_NEON = "\033[38;5;39m"
        PURPLE_NEON = "\033[38;5;135m"
        BORDER_COLOR = "\033[38;5;63m"
        WHITE = "\033[97m"
        GRAY = "\033[90m"
        BOLD = "\033[1m"
        RESET = "\033[0m"

        print(f"""
        {BORDER_COLOR}◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈{RESET}

          {WHITE}{BOLD}W E L C O M E   T O{RESET}
          {PURPLE_NEON}{BOLD}███████╗████████╗███████╗ {BLUE_NEON}█████╗  ███╗   ███╗
          {PURPLE_NEON}██╔════╝╚══██╔══╝██╔════╝ {BLUE_NEON}██╔══██╗████╗ ████║
          {PURPLE_NEON}███████╗   ██║   █████╗   {BLUE_NEON}███████║██╔████╔██║
          {PURPLE_NEON}╚════██║   ██║   ██╔══╝   {BLUE_NEON}██╔══██║██║╚██╔╝██║
          {PURPLE_NEON}███████║   ██║   ███████╗ {BLUE_NEON}██║  ██║██║ ╚═╝ ██║
          {PURPLE_NEON}╚══════╝   ╚═╝   ╚══════╝ {BLUE_NEON}╚═╝  ╚═╝╚═╝     ╚═╝{RESET}
                                             {GRAY}// SYSTEM AUTHENTICATION{RESET}
        {BORDER_COLOR}◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈ ⟡ ◈{RESET}
        """)

    print_steam_banner()
    while True:
        print("\033[36m1. Войти в аккаунт")
        print("2. Зарегистрироваться")
        print("3. Выйти из программы\033[0m")

        choice = input("\n\033[32mВыберите действие (1-3): \033[0m")

        if choice == "3":
            print("\n\033[32mДо свидания! Закрытие Steam...\033[0m")
            break

        elif choice == "2":
            print("\n\033[33m--- Регистрация нового игрока ---\033[0m")
            name = input("Придумайте логин (имя): ").strip().lower()

            if not name:
                print("\033[31mЛогин не может быть пустым!\033[0m")
                continue
            if name == "sama":
                print("\033[31mЛогин sama занят!\033[0m")
                continue
            if name in users_db:
                print("\033[31mТакой логин уже занят!\033[0m")
                continue


            while True:
                password = input("Придумайте пароль (не менее 6 символов): ").strip()
                if len(password) >= 6:
                    break
                print("\033[31m Пароль слишком короткий! Введите минимум 6 символов.\033[0m")

            users_db[name] = {
                "password": password,
                "role": "user",
                "balance": 0.0,
                "my_games": []
            }
            save_users(users_db)

            print(f"\n\033[32m Регистрация успешна!\033[0m")
            print(f" Ваш пароль сохранен.")
            continue

        elif choice == "1":
            name = input("Введите логин: ").strip().lower()
            password = input("Введите пароль: ")

            if name == "sama" and password == "teacher2017":
                print("\n\033[32mСтраница админа открыта\033[0m")
                print("\033[32mЗдравствуйте, Сяма!\033[0m")
                role = "admin"
            elif name in users_db and users_db[name]["password"] == password:
                print("\n\033[32mСтраница студента открыта\033[0m")
                print(f"\033[32mЗдравствуйте, {name.title()}!\033[0m")
                role = users_db[name]["role"]
            else:
                print("\n\033[31mНеудачный вход! Неверное имя пользователя или пароль!\033[0m")
                continue

            current_user = users_db[name]
            library.balance = current_user.get("balance", 0.0)
            library.my_games = []
            saved_titles = current_user.get("my_games", [])
            for i in library.show_games():
                if i.title in saved_titles:
                    library.my_games.append(i)

            if role == "admin":
                print("""\033[35m
                    ╔══════════════════════════════════════════╗
                    ║           🎮 WELCOME TO STEAM            ║
                    ╠══════════════════════════════════════════╣
                    ║           ПАНЕЛЬ АДМИНИСТРАТОРА          ║
                    ╚══════════════════════════════════════════╝
                                    \033[0m""")
                while True:
                    print("\033[36m1. Посмотреть каталог игр")
                    print("2. Искать игру")
                    print("3. Добавить игру")
                    print("4. Поменять цену игры")
                    print("5. Удалить игру")
                    print("6. Посмотреть всех пользователей")
                    print("7. Выход из аккаунта\033[0m")

                    admin_choice = input("\n\033[32mВыберите пункт меню (1-7): \033[0m")

                    if admin_choice == "1":
                        games = library.show_games()
                        print("\n\033[33m--- Каталог игр ---\033[0m")
                        i = 1
                        for game in games:
                            print(f"{i}. {game}")
                            i += 1

                    elif admin_choice == "2":
                        game_name = input("Введите название игры для поиска: ").lower()
                        print("\n\033[33m--- Результаты поиска ---\033[0m")
                        found = False
                        i = 1
                        for game in library.show_games():
                            if game_name in game.title.lower():
                                print(f"{i}. {game}")
                                found = True
                                i += 1
                        if not found:
                            print("\033[31mИгры с таким названием не найдены.\033[0m")

                    elif admin_choice == "3":
                        title = input("Введите название новой игры: ").strip()
                        if not title:
                            print("\033[31m Название игры не может быть пустым!\033[0m")
                            continue

                        try:
                            price = float(input("Введите цену игры (AZN): "))
                            if price < 0:
                                print("\033[31m Цена не может быть отрицательной!\033[0m")
                            else:
                                success = library.add_game(Game(title, price))
                                if success:
                                    save_games(library)
                                    print(f"\n\033[32m Игра '{title}' успешно добавлена!\033[0m")
                                else:
                                    print(
                                        f"\n\033[31m Ошибка: Игра с названием '{title}' уже существует в каталоге!\033[0m")
                        except ValueError:
                            print("\033[31m Ошибка: цена должна быть числом!\033[0m")

                    elif admin_choice == "4":
                        title = input("Введите точное название игры, у которой хотите поменять цену: ")
                        found = False
                        for game in library.show_games():
                            if game.title.lower() == title.lower():
                                try:
                                    new_price = float(input(f"Текущая цена: {game.price} AZN. Введите новую цену: "))
                                    if new_price < 0:
                                        print("\033[31mЦена не может быть отрицательной!\033[0m")
                                    else:
                                        game.price = new_price
                                        save_games(library)
                                        print("\n\033[32m Цена успешно изменена!\033[0m")
                                except ValueError:
                                    print("\033[31m Ошибка: цена должна быть числом!\033[0m")
                                found = True
                                break
                        if not found:
                            print("\033[31m Игра с таким названием не найдена.\033[0m")

                    elif admin_choice == "5":
                        title = input("Введите точное название игры для удаления: ")
                        found = False
                        for game in library.show_games():
                            if game.title.lower() == title.lower():
                                library.games.remove(game)
                                save_games(library)
                                print(f"\n\033[32m Игра '{game.title}' удалена из каталога!\033[0m")
                                found = True
                                break
                        if not found:
                            print("\033[31m Игра с таким названием не найдена.\033[0m")

                    elif admin_choice == "6":
                        print("\n\033[33m--- Список всех пользователей ---\033[0m")
                        i = 1
                        for u_name, u_data in users_db.items():
                            user_games = u_data.get("my_games", [])


                            if user_games:
                                games_str = ", ".join(user_games)
                            else:
                                games_str = "нет игр"


                            print(
                                f"{i}. Логин: {u_name} | Роль: {u_data['role']} | Баланс: {u_data.get('balance', 0.0)} AZN\n   Игры: {games_str}")
                            i += 1


                    elif admin_choice == "7":
                        print("\n\033[32mВыход из панели администратора...\033[0m")
                        break
                    else:
                        print("\n\033[31mНеверный выбор, введите число от 1 до 7.\033[0m")

            else:
                print("""\033[35m
                    ╔══════════════════════════════════════════╗
                    ║           🎮 WELCOME TO STEAM            ║
                    ╠══════════════════════════════════════════╣
                    ║                  МЕНЮ                    ║
                    ╚══════════════════════════════════════════╝
                                    \033[0m""")
                while True:
                    print("-" * 42)
                    print(f"💰 \033[34mВаш баланс: {library.balance} AZN\033[0m")
                    print("-" * 42)
                    print("\033[36m1. Посмотреть каталог игр")
                    print("2. Посмотреть мою библиотеку (купленные)")
                    print("3. Купить игру")
                    print("4. Пополнить баланс")
                    print("5. Выход\033[0m")

                    choice = input("\n\033[32mВыберите пункт меню (1-5): \033[0m")

                    if choice == "1":
                        if choice == "1":
                            games = library.show_games()
                            print("\n\033[33m--- Каталог игр ---\033[0m")
                            i = 1
                            for game in games:
                                is_bought = any(g.title.lower() == game.title.lower() for g in library.my_games)
                                status_text = " | Статус: куплена" if is_bought else " | Статус: доступна"
                                print(f"{i}. {game}{status_text}")
                                i += 1

                    elif choice == "2":
                        if not library.my_games:
                            print("\n\033[31mВаша библиотека пуста. Вы еще ничего не купили.\033[0m")
                        else:
                            print("\n\033[33m--- Купленные игры ---\033[0m")
                            i = 1
                            for game in library.my_games:
                                print(f"{i}. {game.title}")
                                i += 1

                    elif choice == "3":
                        need_ai = input("\n Нужна помощь AI-помощника с выбором игры? (да/нет): ").lower()
                        if need_ai in ("да", "da"):
                            wishes = input("Во что любите играть или какое настроение?: ")
                            print("\n\033[33m AI подбирает игру под ваш баланс...\033[0m")
                            advice = ask_ai_recommendation(library.show_games(), library.balance, wishes)
                            print(f"\n\033[33m Совет от Steam AI:\033[0m\n{advice}\n")

                        title = input("Введите точное название игры, которую хотите купить: ")
                        result = library.buy_game(title)

                        if result is True:
                            current_user["balance"] = library.balance
                            current_user["my_games"] = [g.title for g in library.my_games]
                            save_users(users_db)
                            print("\n\033[32m Поздравляем! Игра успешно куплена и добавлена в библиотеку.\033[0m")
                        elif result is False:
                            print("\n\033[31m Эта игра уже есть в вашей библиотеке!\033[0m")
                        elif result == "no_money":
                            print("\n\033[31m Недостаточно средств на балансе! Пополните счет.\033[0m")
                        else:
                            print("\n\033[31m Игра с таким названием не найдена в каталоге.\033[0m")

                    elif choice == "4":
                        try:
                            amount = float(input("Введите сумму для пополнения (AZN): "))
                            if amount > 0:
                                library.add_balance(amount)
                                current_user["balance"] = library.balance
                                save_users(users_db)
                                print(f"\n\033[32m Баланс успешно пополнен на {amount} AZN!\033[0m")
                            else:
                                print("\n\033[31m Сумма должна быть больше нуля.\033[0m")
                        except ValueError:
                            print("\n\033[31m Ошибка: введите число!\033[0m")

                    elif choice == "5":
                        print("\n\033[32mВыход из аккаунта...\033[0m")
                        break
                    else:
                        print("\n\033[31m Неверный выбор, введите число от 1 до 5.\033[0m")
        else:
            print("\n\033[31m Неверный выбор, введите число от 1 до 3.\033[0m")


if __name__ == "__main__":
    main()