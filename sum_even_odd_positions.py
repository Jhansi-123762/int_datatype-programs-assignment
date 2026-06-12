# Program to calculate sum of digits at odd and even positions

num = int(input("Enter a number: "))

temp = num
odd_sum = 0
even_sum = 0
position = 1

while temp > 0:
    digit = temp % 10

    if position % 2 == 0:
        even_sum += digit
    else:
        odd_sum += digit

    position += 1
    temp //= 10

print("Sum of digits at odd positions:", odd_sum)
print("Sum of digits at even positions:", even_sum)

   #Smaple Output:
#     Enter a number: 12345
# Sum of digits at odd positions: 9
# Sum of digits at even positions: 6