################################################
#Assignment 2
################################################

#Q1
# def filter_words(words, k):
#     list2 = []

#     for word in words:
#         if len(word) > k:
#             list2.append(word)

#     return list2


# words = ["apple", "pie", "banana"]
# key = 3

# result = filter_words(words, key)
# print("Words with more than", key, "letters:", result)

################################################################################
#Q2
# def area(name,r=None,l=None,w=None):
#     if name.lower() == "circle":
#         return 3.14 * r * r
#     elif name.lower() == "square":
#         return r * r
#     elif name.lower() == "rectangle":
#         return l * w
#     else:
#         return "Shape not found"

# name=input("Enter the name of the shape: ")

# if name=="circle":
#     r=int(input("Enter the radius: "))
#     print(area(name,r))
# elif name=="square":
#     r=int(input("Enter the radius: "))
#     print(area(name,r))
# elif name=="rectangle":
#     l=int(input("Enter the length: "))
#     w=int(input("Enter the width: "))
#     print(area(name,l=l,w=w))

################################################################################
#Q3
# email = input("Enter your email address: ")
# if "@" in email:
#     email_list=email.split("@")
#     username=email_list[0]
#     domain=email_list[1]
#     print("Username is",username)
#     print("Domain name is",domain)
# else:
#     print("Invalid email address")


################################################################################
#Q4
# my_list = [10, "apple", 20, True, 5]
# total=0
# for i in my_list:
#     if type(i) in (int,float):
#         total+=i
# print(total)
        



    
# class Restaurant:
#     def __init__(self, menu_items, book_table, customer_orders):
#         self.menu_items = menu_items          
#         self.book_table = book_table          
#         self.customer_orders = customer_orders  

#     def add_item_to_menu(self, item, price):
#         self.menu_items[item] = price
#         print("Item added successfully")
    
#     def book_tables(self, table_number):
#         if table_number in self.book_table:
#             print("Table is already booked")
#         else:
#             self.book_table.append(table_number)
#             print("Table booked successfully")
    
#     def take_order(self, customer_name, order_items):
#         if isinstance(order_items, str):
#             order_items = [order_items]
#         if customer_name in self.customer_orders:
#             self.customer_orders[customer_name].extend(order_items)
#         else:
#             self.customer_orders[customer_name] = order_items
#         print("Order taken successfully")
    
#     def generate_bill(self, customer_name):
#         total = 0
#         for item in self.customer_orders[customer_name]:
#             if item in self.menu_items:
#                 total += self.menu_items[item]
#             else:
#                 print(f"Warning: {item} not found in menu")
#         print("Total bill is", total)

#     def print_menu(self):
#         print("Menu items:", self.menu_items)

#     def print_table_reservations(self):
#         print("Table reservations:", self.book_table)

#     def print_customer_orders(self):
#         print("Customer orders:", self.customer_orders)
    
#     def print_all(self):
#         print("Menu items:", self.menu_items)
#         print("Table reservations:", self.book_table)
#         print("Customer orders:", self.customer_orders)


# menu_items = {
#     "pizza": 100,
#     "burger": 50,
#     "fries": 30
# }
# book_table = ["1", "2", "3"]
# customer_orders = {
#     "Ahmed": ["pizza", "burger"],
#     "Mohamed": ["fries"]
# }

# restaurant = Restaurant(menu_items, book_table, customer_orders)
# restaurant.add_item_to_menu("coke", 15)
# restaurant.book_tables("4")
# restaurant.take_order("Ahmed", "fries")
# restaurant.generate_bill("Ahmed") 
# restaurant.print_all()



################################################################################
#Q6


# class Bike:
#     def __init__(self, name, price):
#         self.__name = name
#         self.__price = price


#     def get_name(self):
#         return self.__name

#     def get_price(self):
#         return self.__price


#     def set_name(self, name):
#         self.__name = name

#     def set_price(self, price):
#         self.__price = price


# class Customer:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age

#     def get_name(self):
#         return self.__name

#     def get_age(self):
#         return self.__age

#     def set_name(self, name):
#         self.__name = name

#     def set_age(self, age):
#         self.__age = age


# class MainBikeRental:
#     def __init__(self, bikes=None, rentals=None):
#         self.__bikes = bikes if bikes is not None else []
#         self.__rentals = rentals if rentals is not None else []


#     def get_bikes(self):
#         return self.__bikes

#     def get_rentals(self):
#         return self.__rentals

#     def set_bikes(self, bikes):
#         self.__bikes = bikes

#     def set_rentals(self, rentals):
#         self.__rentals = rentals

#     def addBike(self, bike):
#         self.__bikes.append(bike)
#         print("Bike added successfully")


#     def requestBike(self, customer, number_of_bikes):
#         if customer.get_age() <= 6:
#             print("Customer must be older than 6 years")
#             return

#         if number_of_bikes <= 0:
#             print("Number of bikes must be greater than zero")
#             return

#         if len(self.__bikes) >= number_of_bikes:
#             rented_bikes = self.__bikes[:number_of_bikes]

#             self.__bikes = self.__bikes[number_of_bikes:]

#             self.__rentals.append({
#                 "customer": customer,
#                 "bikes": rented_bikes
#             })

#             print(f"{number_of_bikes} bike(s) rented successfully")

#         else:
#             print("Please wait 10 minutes")


#     def returnBike(self, rentalTime, num_of_bikes):
#         if rentalTime < 0 or num_of_bikes <= 0:
#             print("Invalid rental time or number of bikes")
#             return 0

#         if not self.__rentals:
#             print("No bikes have been rented")
#             return 0

#         rented_count = sum(
#             len(rental["bikes"]) for rental in self.__rentals
#         )

#         if num_of_bikes > rented_count:
#             print("Cannot return more bikes than rented")
#             return 0

#         remaining = num_of_bikes

#         while remaining > 0:
#             rental = self.__rentals[0]
#             bikes_to_return = min(
#                 remaining, len(rental["bikes"])
#             )

#             returned_bikes = rental["bikes"][:bikes_to_return]
#             rental["bikes"] = rental["bikes"][bikes_to_return:]

#             self.__bikes.extend(returned_bikes)
#             remaining -= bikes_to_return

#             if len(rental["bikes"]) == 0:
#                 self.__rentals.pop(0)

#         bill = rentalTime * 40

#         print(f"{num_of_bikes} bike(s) returned successfully")
#         print(f"Total bill: {bill}")

#         return bill

#     def totalCost(self):
#         total = sum(bike.get_price() for bike in self.__bikes)

#         print(f"Total cost of bikes in shop: {total}")
#         return total


# bike1 = Bike("Mountain Bike", 5000)
# bike2 = Bike("Road Bike", 4000)
# bike3 = Bike("City Bike", 3000)

# customer1 = Customer("Ahmed", 20)

# shop = MainBikeRental()

# shop.addBike(bike1)
# shop.addBike(bike2)
# shop.addBike(bike3)

# print("\nAvailable bikes:", len(shop.get_bikes()))

# shop.requestBike(customer1, 2)

# print("Available bikes after rental:", len(shop.get_bikes()))

# bill = shop.returnBike(3, 1)

# print("Available bikes after return:", len(shop.get_bikes()))

# shop.totalCost()

