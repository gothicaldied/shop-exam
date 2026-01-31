class Shop:
    def __init__(self):
        self.products = {
            "apple": 20,
            "banana": 15,
            "milk": 30,
            "bread": 25,
            "cheese": 60
        }
        self.balance = 100
        self.cart = []

    def show_products(self):
        for p in self.products:
            print(p, "-", self.products[p], "грн")

    def buy_product(self):
        try:
            if len(self.cart) == 5:
                print("Максимум 5 товарів")
                return

            name = input("Товар: ")

            if name not in self.products:
                print("Немає товару")
                return

            price = self.products[name]

            if self.balance < price:
                print("Недостатньо коштів")
                return

            self.balance -= price
            self.cart.append(name)

            print("Куплено:", name)
            print("Баланс:", self.balance)

        except:
            print("Помилка")

    def show_cart(self):
        print("Кошик:", self.cart)

    def add_money(self):
        try:
            self.balance += int(input("Сума: "))
            print("Баланс:", self.balance)
        except:
            print("Помилка: введіть число")


shop = Shop()

while True:
    cmd = input("Команда (products/buy/cart/add/exit): ")

    if cmd == "products":
        shop.show_products()
    elif cmd == "buy":
        shop.buy_product()
    elif cmd == "cart":
        shop.show_cart()
    elif cmd == "add":
        shop.add_money()
    elif cmd == "exit":
        break
    else:
        print("Невідома команда")
