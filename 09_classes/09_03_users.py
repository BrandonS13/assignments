# same concepts as last 2 lessons  

class User:
    def __init__(self, first_name, last_name, age, hometown):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.hometown = hometown

    def describe_user(self):
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Hometown: {self.hometown}")

    def greet_user(self):
        print(f"Hello {self.first_name}!")


user1 = User("Cris", "Santos", 18, "Bethlehem")
user2 = User("Liam", "Manners", 18, "Souderton")
user3 = User("Alexis", "Zurita", 18, "Norristown")

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()