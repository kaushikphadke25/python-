n = int(input("Enter the number:"))
temp = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if temp == reverse:
    print("Number is Palindrome")
else:
    print("Number is not Palindrome")