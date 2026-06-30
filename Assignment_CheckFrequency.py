# Dictionary
test_dict = {
    "Codingal": 3,
    "is": 2,
    "best": 2,
    "for": 2,
    "Coding": 1
}

print("Dictionary:")
print(test_dict)

value = int(input("\nEnter the value whose frequency you want to check: "))

frequency = 0

for key in test_dict:
    if test_dict[key] == value:
        frequency += 1

print("\nFrequency of", value, "=", frequency)