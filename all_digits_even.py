# Program to check whether all digits of a given number are even

num = int(input("Enter a number: "))

temp = num
all_even = True

while temp > 0:
    digit = temp % 10

    if digit % 2 != 0:
        all_even = False
        break

    temp //= 10

if all_even:
    print("All digits are even")
else:
    print("Not all digits are even")

#  sample outpu
# Enter a number: 12345678
# Not all digits are even