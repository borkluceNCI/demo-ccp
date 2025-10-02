capCount = input("Enter how many caps you want: ")
shirtCount = input("Enter how many shirts you want: ")
hoodieCount = input("Enter how many hoodies you want: ")

price = int(capCount)*5 + int(shirtCount)*10 + int(hoodieCount)*20

print("Your total price is: " + str(price) + " euros")