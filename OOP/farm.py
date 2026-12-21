class Animal:
    name = ""
    price = 0
    product = ""
    product_price = 0
    grow_days = 0

    def __init__(self):
        self.age = 0
        self.fed = False
        self.products = 0

    def is_adult(self):
        return self.age >= self.grow_days

    def stage(self):
        if self.is_adult():
            return "взрослое"
        return f"молодое ({self.age}/{self.grow_days} дн.)"

    def feed(self):
        self.fed = True

    def next_day(self):
        if self.fed:
            if self.is_adult():
                self.products += 1
            else:
                self.age += 1
        self.fed = False

    def collect(self):
        amount = self.products
        self.products = 0
        return amount


class Chicken(Animal):
    name = "Курица"
    price = 30
    product = "Яйца"
    product_price = 10
    grow_days = 2


class Cow(Animal):
    name = "Корова"
    price = 250
    product = "Молоко"
    product_price = 60
    grow_days = 4


class Sheep(Animal):
    name = "Овца"
    price = 150
    product = "Шерсть"
    product_price = 40
    grow_days = 3


class Goat(Animal):
    name = "Коза"
    price = 120
    product = "Козье молоко"
    product_price = 35
    grow_days = 3


class Plant:
    name = ""
    seed_price = 0
    sell_price = 0
    grow_days = 0
    harvest_amount = 0

    def __init__(self):
        self.days = 0
        self.watered = False

    def is_ripe(self):
        return self.days >= self.grow_days

    def stage(self):
        if self.is_ripe():
            return "созрело"
        if self.days == 0:
            return "семя"
        return f"росток ({self.days}/{self.grow_days} дн.)"

    def water(self):
        self.watered = True

    def next_day(self):
        if self.watered and not self.is_ripe():
            self.days += 1
        self.watered = False


class Wheat(Plant):
    name = "Пшеница"
    seed_price = 5
    sell_price = 8
    grow_days = 2
    harvest_amount = 2


class Corn(Plant):
    name = "Кукуруза"
    seed_price = 10
    sell_price = 12
    grow_days = 3
    harvest_amount = 3


class Potato(Plant):
    name = "Картофель"
    seed_price = 15
    sell_price = 15
    grow_days = 3
    harvest_amount = 4


class Carrot(Plant):
    name = "Морковь"
    seed_price = 8
    sell_price = 10
    grow_days = 2
    harvest_amount = 2


ANIMALS = [Chicken, Cow, Sheep, Goat]
PLANTS = [Wheat, Corn, Potato, Carrot]


class Farm:
    def __init__(self):
        self.max_fields = 5
        self.max_animals = 3
        self.plants = []
        self.animals = [Chicken()]
        self.seeds = {Wheat: 2}
        self.storage = {}

    def add_to_storage(self, name, amount):
        self.storage[name] = self.storage.get(name, 0) + amount

    def free_fields(self):
        return self.max_fields - len(self.plants)

    def free_places(self):
        return self.max_animals - len(self.animals)

    def is_upgraded(self):
        return self.max_fields > 5 or self.max_animals > 3

    def next_day(self):
        for animal in self.animals:
            animal.next_day()
        for plant in self.plants:
            plant.next_day()

    def show(self):
        print(f"Поля: {len(self.plants)}/{self.max_fields}")
        for plant in self.plants:
            water = "полито" if plant.watered else "не полито"
            print(f"  {plant.name}: {plant.stage()}, {water}")
        print(f"Места для животных: {len(self.animals)}/{self.max_animals}")
        for animal in self.animals:
            fed = "накормлено" if animal.fed else "голодное"
            print(f"  {animal.name}: {animal.stage()}, {fed}, продукция: {animal.products}")
        seeds = ", ".join(f"{k.name}: {v}" for k, v in self.seeds.items() if v > 0)
        print(f"Семена: {seeds or 'нет'}")
        storage = ", ".join(f"{k}: {v}" for k, v in self.storage.items() if v > 0)
        print(f"Склад: {storage or 'пусто'}")


class Farmer:
    def __init__(self):
        self.money = 100
        self.farm = Farm()

    def field_upgrade_price(self):
        return 100 * (self.farm.max_fields - 4)

    def place_upgrade_price(self):
        return 200 * (self.farm.max_animals - 2)

    def buy_seeds(self, plant_class, count):
        cost = plant_class.seed_price * count
        if count <= 0 or cost > self.money:
            print("Недостаточно денег или неверное количество.")
            return False
        self.money -= cost
        self.farm.seeds[plant_class] = self.farm.seeds.get(plant_class, 0) + count
        print(f"Куплено семян «{plant_class.name}»: {count} за {cost} монет.")
        return True

    def buy_animal(self, animal_class):
        if self.farm.free_places() <= 0:
            print("Нет свободных мест для животных.")
            return False
        if animal_class.price > self.money:
            print("Недостаточно денег.")
            return False
        self.money -= animal_class.price
        self.farm.animals.append(animal_class())
        print(f"Куплено животное: {animal_class.name}.")
        return True

    def plant(self, plant_class):
        seeds = self.farm.seeds.get(plant_class, 0)
        count = min(seeds, self.farm.free_fields())
        if count <= 0:
            print("Нет семян или свободных полей.")
            return False
        for _ in range(count):
            self.farm.plants.append(plant_class())
        self.farm.seeds[plant_class] = seeds - count
        print(f"Посажено «{plant_class.name}»: {count}.")
        return True

    def feed_animals(self):
        if not self.farm.animals:
            print("Нет животных.")
            return False
        for animal in self.farm.animals:
            animal.feed()
        print("Все животные накормлены.")
        return True

    def water_plants(self):
        if not self.farm.plants:
            print("Нет растений.")
            return False
        for plant in self.farm.plants:
            plant.water()
        print("Все растения политы.")
        return True

    def harvest(self):
        ripe = [p for p in self.farm.plants if p.is_ripe()]
        if not ripe:
            print("Нет созревших растений.")
            return False
        for plant in ripe:
            self.farm.add_to_storage(plant.name, plant.harvest_amount)
            self.farm.plants.remove(plant)
        print(f"Собрано растений: {len(ripe)}.")
        return True

    def collect_products(self):
        total = 0
        for animal in self.farm.animals:
            amount = animal.collect()
            if amount:
                self.farm.add_to_storage(animal.product, amount)
                total += amount
        if total == 0:
            print("Нет продукции для сбора.")
            return False
        print(f"Собрано продукции: {total}.")
        return True

    def sell(self):
        prices = {p.name: p.sell_price for p in PLANTS}
        prices.update({a.product: a.product_price for a in ANIMALS})
        income = sum(prices[name] * count for name, count in self.farm.storage.items())
        if income == 0:
            print("Склад пуст.")
            return False
        self.money += income
        self.farm.storage.clear()
        print(f"Всё продано за {income} монет.")
        return True

    def upgrade_fields(self):
        price = self.field_upgrade_price()
        if price > self.money:
            print("Недостаточно денег.")
            return False
        self.money -= price
        self.farm.max_fields += 1
        print(f"Добавлено поле. Теперь полей: {self.farm.max_fields}.")
        return True

    def upgrade_places(self):
        price = self.place_upgrade_price()
        if price > self.money:
            print("Недостаточно денег.")
            return False
        self.money -= price
        self.farm.max_animals += 1
        print(f"Добавлено место. Теперь мест: {self.farm.max_animals}.")
        return True


class Game:
    ACTIONS_PER_DAY = 3
    GOAL = 100000

    def __init__(self):
        self.farmer = Farmer()
        self.day = 1
        self.actions = 0

    def ask_number(self, text, low, high):
        while True:
            value = input(text)
            if value.isdigit() and low <= int(value) <= high:
                return int(value)
            print("Неверный ввод.")

    def choose(self, classes, price_attr):
        for i, cls in enumerate(classes, 1):
            print(f"{i}. {cls.name} — {getattr(cls, price_attr)} монет")
        print("0. Назад")
        number = self.ask_number("Выбор: ", 0, len(classes))
        if number == 0:
            return None
        return classes[number - 1]

    def buy_seeds(self):
        plant_class = self.choose(PLANTS, "seed_price")
        if plant_class is None:
            return False
        count = self.ask_number("Количество: ", 1, 1000)
        return self.farmer.buy_seeds(plant_class, count)

    def buy_animal(self):
        animal_class = self.choose(ANIMALS, "price")
        if animal_class is None:
            return False
        return self.farmer.buy_animal(animal_class)

    def plant(self):
        plant_class = self.choose(PLANTS, "seed_price")
        if plant_class is None:
            return False
        return self.farmer.plant(plant_class)

    def night(self):
        print("\nНаступила ночь. Фермер идёт спать...")
        self.farmer.farm.next_day()
        self.day += 1
        self.actions = 0
        print(f"Наступил день {self.day}.")

    def show_status(self):
        print(f"\n===== День {self.day} | Монеты: {self.farmer.money} | "
              f"Действий осталось: {self.ACTIONS_PER_DAY - self.actions} =====")
        self.farmer.farm.show()

    def is_won(self):
        return self.farmer.money >= self.GOAL and self.farmer.farm.is_upgraded()

    def run(self):
        print("Симулятор фермера. Цель: улучшить ферму и заработать 100000 монет.")
        while True:
            self.show_status()
            print(f"1. Купить семена\n"
                  f"2. Купить животное\n"
                  f"3. Посадить семена\n"
                  f"4. Покормить животных\n"
                  f"5. Полить растения\n"
                  f"6. Собрать урожай\n"
                  f"7. Собрать продукцию животных\n"
                  f"8. Продать всё со склада\n"
                  f"9. Добавить поле ({self.farmer.field_upgrade_price()} монет)\n"
                  f"10. Добавить место для животного ({self.farmer.place_upgrade_price()} монет)\n"
                  f"11. Лечь спать\n"
                  f"0. Выход")
            choice = self.ask_number("Выберите действие: ", 0, 11)
            if choice == 0:
                print("Игра окончена.")
                break
            if choice == 11:
                self.night()
                continue
            actions = {
                1: self.buy_seeds,
                2: self.buy_animal,
                3: self.plant,
                4: self.farmer.feed_animals,
                5: self.farmer.water_plants,
                6: self.farmer.harvest,
                7: self.farmer.collect_products,
                8: self.farmer.sell,
                9: self.farmer.upgrade_fields,
                10: self.farmer.upgrade_places,
            }
            if actions[choice]():
                self.actions += 1
            if self.is_won():
                print(f"\nПобеда! Ферма улучшена и заработано {self.farmer.money} монет за {self.day} дн.")
                break
            if self.actions >= self.ACTIONS_PER_DAY:
                self.night()


if __name__ == "__main__":
    Game().run()
