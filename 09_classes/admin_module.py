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


class Privileges:
    def __init__(self):
        self.privileges = ["can add post", "can delete post", "can ban user"]

    def show_privileges(self):
        for privilege in self.privileges:
            print(privilege)


class Admin(User):
    def __init__(self, first_name, last_name, age, hometown):
        super().__init__(first_name, last_name, age, hometown)
        self.privileges = Privileges()