from game import Game
from library import Library

lib = Library()
lib.add_game(Game("Counter Strike 2", 0.0))
assert len(lib.show_games()) == 1

lib = Library()
lib.add_game(Game("Dead By Daylight", 25.0))
lib.add_balance(50.0)
assert lib.buy_game("Dead By Daylight") == True
assert len(lib.my_games) == 1

assert lib.buy_game("Dead By Daylight") == False

lib2 = Library()
lib2.add_game(Game("Mortal Kombat 11", 59.99))
lib2.add_balance(10.0)
assert lib2.buy_game("Mortal Kombat 11") == "no_money"

assert lib.buy_game("Cyberpunk 2077") is None

print('молодец')