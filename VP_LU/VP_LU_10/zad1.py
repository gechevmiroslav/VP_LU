class Product:
    def __init__(self, id_num, type, brand, price, quantity):
        self.id_num = id_num
        self.type = type
        self.brand = brand
        self.price = price
        self.quantity = quantity

    def info(self):
        print("ID: ", self.id_num)
        print("Type: ", self.type)
        print("Brand: ", self.brand)
        print("Price:", f"{self.price:.4f} EUR")
        print("Quantity: ", self.quantity)

    def discount(self):
        if 35 <= self.price <= 55:
            self.price = self.price * 0.80
        elif 20 <= self.price < 35:
            self.price = self.price * 0.90

class Phone(Product):
    def __init__(self, id_num, type, brand, price, quantity, model, color, manufact_year):
        super().__init__(id_num, type, brand, price, quantity)
        self.model = model
        self.color = color
        self.manufact_year = manufact_year

    def info(self):
        super().info()
        print("Model: ", self.model)
        print("Color: ", self.color)
        print("Manufact_year: ", self.manufact_year)

    def discount(self):
        super().discount()
        if 2022 <= self.manufact_year <= 2025:
            self.price = self.price * 0.95
        elif self.manufact_year < 2022:
            self.price = self.price * 0.90

def search_by_id(phones_list, code):
    for phone in phones_list:
        if phone.id_num == code:
            phone.info()
            return
    print("Phone not found.")

def cheapest_by_brand(phones_list, brand):
    cheapest = None
    for phone in phones_list:
        if phone.brand.lower() == brand.lower():
            if cheapest is None or phone.price < cheapest.price:
                cheapest = phone
    return cheapest

def sort_products(phones_list):
    phones_list.sort(key=lambda phone: phone.price, reverse=True)
    for phone in phones_list:
        phone.info()
        print()

phones_list = []
s = int(input("Enter the number of phones: "))

for i in range(s):
    print("Enter information for phone", i + 1)
    id_num = int(input("Enter ID: "))
    type = input("Enter type: ")
    brand = input("Enter brand: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    model = input("Enter model: ")
    color = input("Enter color: ")
    manufact_year = int(input("Enter manufacturing year: "))

    phone = Phone(id_num, type, brand, price, quantity, model, color, manufact_year)
    phone.discount()
    phones_list.append(phone)

code = int(input("Enter ID to search: "))
search_by_id(phones_list, code)

brand = input("Enter brand to find the cheapest phone: ")
cheapest = cheapest_by_brand(phones_list, brand)
if cheapest is not None:
    print("Cheapest phone:")
    cheapest.info()
else:
    print("No phones from this brand were found.")

print("Phones sorted by price (descending):")
sort_products(phones_list)