# Завд 1
data = ("Hello", 25, 3.14, [1, 2, 3])

result = {str(item): type(item).__name__ for item in data}

print(result)


# Завдання 2
def find_min_max(numbers):
    minimum = numbers[0]
    maximum = numbers[0]

    for number in numbers:
        if number < minimum:
            minimum = number
        if number > maximum:
            maximum = number

    return minimum, maximum

numbers = (12, 5, 27, 3, 18, 9)
print("Мінімум і максимум:", find_min_max(numbers))


# Завдання 5
def average(numbers):
    return round(sum(numbers) / len(numbers), 2)

numbers = (10, 20, 30, 40, 50)
print("Середнє значення:", average(numbers))


# Завд 12
def word_lengths(text):
    words = text.split()
    return tuple((word, len(word)) for word in words)

text = "Python is a programming language"
print(word_lengths(text))