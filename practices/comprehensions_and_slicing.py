numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [num for num in numbers if num % 2 == 0]
square_numbers = [num ** 2 for num in numbers]
odd_square_numbers = [num ** 2 for num in numbers if num % 2 != 0]
first_three_elements = numbers[:3]
last_three_elements = numbers[len(numbers) - 3:]
reversed_numbers = numbers[::-1]
dict_numbers_square = {num: num ** 2 for num in numbers}

print("#" * 32)
print(" " * 4 + "COMPREHENSIONS & SLICING" + " " * 4)
print("#" * 32)

print("Even numbers: \n", even_numbers)
print("Square numbers: \n", square_numbers)
print("Odd square numbers: \n", odd_square_numbers)
print("First three elements: \n", first_three_elements)
print("Last three elements: \n", last_three_elements)
print("Reversed numbers: \n", reversed_numbers)
print("Dictionary of numbers and their squares: \n", dict_numbers_square)
