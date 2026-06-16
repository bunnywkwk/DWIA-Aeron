""" #variables

first_name = "Aeron"
last_name = "Solano"

full_name = first_name + " " + last_name

print(full_name)

r = full_name[::-1]
print(r) """

name = "Aeron"
food = "Fries"
games = "CODM"

text1 = "I am {}, i love eating {} and playing {}."
info1 = text1.format(name, food, games)
print(info1)

text2 = "I am {2}, i love eating {1} and playing {0}."
info2 = text2.format(name, food, games)
print(info2)

text3 = "I am {new_name}, I love eating {new_food} and playing {new_games}."
print(text3.format(new_name = "Aeron", new_food = "Burger", new_games= "PUBGM"))

