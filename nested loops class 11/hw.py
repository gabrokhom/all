treasures = {
    "Gold Coin": 100,
    "Emerald": 180,
    "Diamond": 500,
    "Ruby": 250
}

print("Treasures and their values:")
for treasure in treasures:
    print(treasure, "-", treasures[treasure])


total_value = 0

for treasure in treasures:
    total_value = total_value + treasures[treasure]

print("\nTotal value of all treasures:", total_value)

most_valuable = ""
highest_value = 0

for treasure in treasures:
    if treasures[treasure] > highest_value:
        highest_value = treasures[treasure]
        most_valuable = treasure

print("Most valuable treasure:", most_valuable)
print("Value:", highest_value)


treasures["Pearl"] = 300


print("\nUpdated treasure collection:")
for treasure in treasures:
    print(treasure, "-", treasures[treasure])