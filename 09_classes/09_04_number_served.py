# I learned how to change the value of an attribute directly and by using methods.

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, location, price_range):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range
        self.number_served = 0

    def describe_restaurant(self):
        print(f"The restaurant name is {self.restaurant_name}.")
        print(f"The cuisine is {self.cuisine_type}.")
        print(f"The price is {self.price_range}.")

    def open_restaurant(self):
        print("The restaurant is open.")

    def can_you_take_a_date(self):
        if self.price_range > 50:
            print("It's too expensive!")
        else:
            print(f"You can afford {self.restaurant_name}.")

    def set_number_served(self, number):
        self.number_served = number

    def increment_number_served(self, number):
        self.number_served += number


restaurant = Restaurant("Flaming Feathers", "Hot Chicken", "Union", 20)

print(restaurant.number_served)

restaurant.number_served = 10
print(restaurant.number_served)

restaurant.set_number_served(25)
print(restaurant.number_served)

restaurant.increment_number_served(15)
print(restaurant.number_served)