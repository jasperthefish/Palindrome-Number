# Program to check if the given number is a palindrome

number = int(input("Enter an integer: "))

while number <= 0:
    print("Invalid number.")
    number = int(input("Enter an integer: "))


str_number = str(number)
reverse = str_number[::-1]
palindrome = int(reverse)

if palindrome == number:
    print(f"{number} is a palindrome")
else:
    print(f"{number} is not a palindrome")