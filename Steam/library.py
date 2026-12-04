from game import Game


class Library:
    def __init__(self):
        self.games = []
        self.my_games = []
        self.balance = 0.0

    def add_game(self, game):
        for existing_game in self.games:
            if existing_game.title.lower() == game.title.lower():
                return False

        self.games.append(game)
        return True

    def show_games(self):
        return self.games

    def add_balance(self, amount):
        if amount > 0:
            self.balance += amount

    def buy_game(self, title):
        for game in self.games:
            if game.title.lower() == title.lower():
                if game in self.my_games:
                    return False

                if self.balance >= game.price:
                    self.balance -= game.price
                    self.my_games.append(game)
                    return True
                else:
                    return "no_money"

        return None