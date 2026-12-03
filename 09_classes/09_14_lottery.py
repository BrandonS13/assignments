# I learned how to randomly select items from a list using choice

from random import choice

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "A", "B", "C", "D", "E"]

winning_ticket = []

while len(winning_ticket) < 4:
    item = choice(numbers)
    if item not in winning_ticket:
        winning_ticket.append(item)

print(f"Any ticket matching {winning_ticket} wins!")