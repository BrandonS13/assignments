class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, location, price_range):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.location = location
        self.price_range = price_range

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


new_restaurant = Restaurant("flaming feathers", "hot chicken", "Union", 20)

print(new_restaurant.restaurant_name)
print(new_restaurant.cuisine_type)

new_restaurant.describe_restaurant()
new_restaurant.open_restaurant()
new_restaurant.can_you_take_a_date()