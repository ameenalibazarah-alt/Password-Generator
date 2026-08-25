from random import choices, shuffle
from string import ascii_letters, digits, punctuation

numbers = digits
litters = ascii_letters
symbols = punctuation

print ("="*50)
print (" welcome to the password generator! ".center(50, "="))
print(" 💡 Tips for writing a strong password: ".center(50, "="))
print("- Length: Make it at least 12 characters long.")
print("- Variety: Use a mix of letters, numbers, and symbols.")
print("- Privacy: Avoid using your personal info or birthdates.")
print("- Uniqueness: Do not use the same password for all accounts.")
print ("="*50)

while True:
    try:
        total = int(input ('\nEnter The Total Number Of Characters In The Password: '))
        total_letters = int (input ('Enter The Number Of Letters In The Password: '))
        total_numbers = int (input ('Enter The Number Of Numbers In The Password: '))
        total_symbols = int (input ('Enter The Number Of Symbols In The Password: '))
     
        if total_letters + total_numbers + total_symbols != total:
            print ('='*20)
            print ('Invalid Input')
            print ('='*20)
        elif total_letters < 0 or total_numbers < 0 or total_symbols < 0 or  total < 0:
            print ('Invalid Input')
        else:
            break
    except ValueError:
        print ('Invalid Input')

password_list = []

litter = choices (litters, k=total_letters)
password_list.extend(litter)

number = choices(numbers, k=total_numbers)
password_list.extend(number)

symbol = choices(symbols, k=total_symbols)
password_list.extend(symbol)

shuffle(password_list)

password = ('').join(password_list)

print (f"\nGenerator Password Is: {password}")

print("\n" + "=" * 50)
print(" Thank you for using the password generator! ".center(50, "="))
print(" Have a secure day! 👋 ".center(50, "="))
print("=" * 50)