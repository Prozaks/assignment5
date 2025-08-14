
balance = 1000
USSD_pin = "*555*78#"

pin = input("Enter USSD pin: ")
if pin == USSD_pin:
	print("Pin successful")
else:
	print("Invalid pin, try again")
print("1. Buy airtime\n2. Buy data\n3. Borrow money\n4. Check balance\n5. stop operation")
select_option = int(input("Select options: "))
if select_option == 1:
	print("1. MTN\n2. Airtel\n3. Glo\n4. Etiselat")
	select_option = int(input("Select options: "))
	Buy_airtime = int(input("Enter amount to buy: "))
elif select_option == 2:
	print("1. 3GB 3000\n2. 2GB 2000\n3. 1GB 1000")
	select_option = int(input("Select options: "))
elif select_option == 3:
	Borrow_money = float(input("Enter amount to borrow: "))
elif select_option == 4:
	print("Check balance")
elif select_option == 5:
	print("Exit operation")
else:
	print("Invalid input")
