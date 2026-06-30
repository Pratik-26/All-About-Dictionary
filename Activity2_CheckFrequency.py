# Dictionary
test_dict = {
    "Codingal": 2,
    "is": 2,
    "best": 2,
    "for": 2,
    "Coding": 1
}

print("Original Dictionary:")
print(test_dict)

K = 2

count = 0

for key in test_dict:
    if test_dict[key] == K:
        count += 1

print("\nFrequency of", K, "=", count)