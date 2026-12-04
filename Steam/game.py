class Game:
    def __init__(self, title, price=0.0):
        self.title = title
        self.price = price

    def __str__(self):
        price_str = "Бесплатно" if self.price == 0 else f"{self.price} AZN"
        return f"'{self.title}' — {price_str}"