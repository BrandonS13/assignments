from random import choice
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "A", "B", "C", "D", "E"]
my_ticket = [2, 5, "A", "C"]
attempts = 0
while True:
    ticket = []
    while len(ticket) < 4:
        item = choice(numbers)
        if item not in ticket:
            ticket.append(item)
    attempts += 1
    if set(ticket) == set(my_ticket):
        break
print(f"It took {attempts} attempts to match my ticket.")