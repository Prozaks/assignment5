
balance = 1000
USSD_pin = "*555*78#"
transaction = []

transaction_records = {
    "airtime": "airtime",
    "data": "data",
    "borrow": "borrow",
    "check balance": "check balance"
}

pin = input("Enter USSD pin: ")
if pin == USSD_pin:
    print("1. Buy airtime\n2. Buy data\n3. Borrow money\n4. Check balance\n5. Stop operation")
    select_option = int(input("Select option: "))

    # Airtime option
    if select_option == 1:
        airtime_amount = int(input("Enter amount: "))
        if airtime_amount < 100:
            print("Amount not allowed, it must be minimum of 100")
        elif airtime_amount > balance:
            print("Insufficient fund")
        elif airtime_amount > 1000:
            print("Amount exceeds the limit of 1000")
        else:
            balance -= airtime_amount
            print("Transaction successful")
            print(f"Remaining balance is {balance}")
            transaction.append(f"Airtime: {airtime_amount}")

    # Data option
    elif select_option == 2:
        print("1. 3GB\n2. 2GB\n3. 1GB")
        data_choice = int(input("Enter data choice: "))

        if data_choice == 1:
            rate = 1000
            plan = "3GB"
        elif data_choice == 2:
            rate = 750
            plan = "2GB"
        elif data_choice == 3:
            rate = 500
            plan = "1GB"
        else:
            print("Invalid data plan")
            exit()

        data_amount = int(input(f"Enter amount for {plan}: "))
        if data_amount > balance:
            print("Insufficient fund")
        elif data_amount != rate:
            print(f"Amount must be exactly {rate}")
        else:
            balance -= data_amount
            print(f"{plan} purchased successfully")
            print(f"Remaining balance is {balance}")
            transaction.append(f"Data: {plan} for {data_amount}")

    # Borrow option
    elif select_option == 3:
        amount_borrow = float(input("Enter amount to borrow: "))
        if amount_borrow < 100 or amount_borrow > 1000:
            print("Amount not allowed, it must be within the range 100 - 1000")
        else:
            balance += amount_borrow
            print(f"You have successfully borrowed {amount_borrow}")
            print(f"Your new balance is {balance}")
            transaction.append(f"Borrowed: {amount_borrow}")

    # Check option
    elif select_option == 4:
        if balance < 0:
            print("Error: Invalid balance state!")
        else:
            print(f"Your balance is {balance}")
            transaction.append(f"Checked balance: {balance}")

    # Stop option
    elif select_option == 5:
        print("Operation stopped")
    else:
        print("Invalid option selected")

    # Show transaction history
    print("\n=== Transaction History ===")
    if transaction:
        for t in transaction:
            print("-", t)
    else:
        print("No transactions recorded.")
else:
    print("Invalid pin, try again")













































































































'''
balance = 1000
USSD_pin = "1"
transaction = []

transaction_records = {
	"airtime": "airtime",
	"data": "data",
	"borrow": "borrow",
	"check balance": "check balance"
	}

pin = input("Enter USSD pin: ")
if pin == USSD_pin:
    print("1. Buy airtime\n2. Buy data\n3. Borrow money\n4. Check balance\n5. Stop operation")
    select_option = int(input("Select option: "))

    # Airtime option
    if select_option == 1:
        airtime_amount = int(input("Enter amount: "))
        if airtime_amount < 100:
            print("Amount not allowed, it must be minimum of 100")
        elif airtime_amount > balance:
            print("Insufficient fund")
        elif airtime_amount > 1000:
            print("Amount exceeds the limit of 1000")
        else:
            balance -= airtime_amount
            print("Transaction successful")
            print(f"Remaining balance is {balance}")
	    transaction.append(f"Airtime: {airtime_amount}")

    # Data option
    elif select_option == 2:
        print("1. 3GB\n2. 2GB\n3. 1GB")
        data_choice = int(input("Enter data choice: "))

        if data_choice == 1:
            rate = 1000; plan = "3GB"
        elif data_choice == 2:
            rate = 750; plan = "2GB"
        elif data_choice == 3:
            rate = 500; plan = "1GB"
        else:
            print("Invalid data plan")
            exit()

        data_amount = int(input(f"Enter amount for {plan}: "))
        if data_amount > balance:
            print("Insufficient fund")
        elif data_amount != rate:
            print(f"Amount must be exactly {rate}")
        else:
            balance -= data_amount
            print(f"{plan} purchased successfully")
            print(f"Remaining balance is {balance}")
	    transaction.append(f"Data: {data_amount}")

    # Borrow option
    elif select_option == 3:
        amount_borrow = float(input("Enter amount to borrow: "))
        if amount_borrow < 100 or amount_borrow > 1000:
            print("Amount not allowed, it must be within the range 100 - 1000")
        else:
            balance += amount_borrow
            print(f"You have successfully borrowed {amount_borrow}")
            print(f"Your new balance is {balance}")
	    transaction.append(f"Borrow: {amount_borrow}")

    # Check option
    elif select_option == 4:
        if balance < 0:
            print("Error: Invalid balance state!")
        else:
            print(f"Your balance is {balance}")
	    transaction.append(f"Checked balance: {balance}")

    # Stop option
    elif select_option == 5:
        print("Operation stopped")
    else:
        print("Invalid option selected")
else:
    print("Invalid pin, try again")
    print("\ntransaction")
'''


























































































balance = 1000
USSD_pin = "1"

pin = input("Enter USSD pin: ")
if pin == USSD_pin:
    print("1. Buy airtime\n2. Buy data\n3. Borrow money\n4. Check balance\n5. Stop operation")
    select_option = int(input("Select option: "))

    # Airtime option
    if select_option == 1:
        airtime_amount = int(input("Enter amount: "))
        if airtime_amount < 100:
            print("Amount not allowed, it must be minimum of 100")
        elif airtime_amount > balance:
            print("Insufficient fund")
        elif airtime_amount > 1000:
            print("Amount exceeds the limit of 1000")
        else:
            balance -= airtime_amount
            print("Transaction successful")
            print(f"Remaining balance is {balance}")

    # Data option
    elif select_option == 2:
        print("1. 3GB\n2. 2GB\n3. 1GB")
        data_choice = int(input("Enter data choice: "))

        if data_choice == 1:
            rate = 1000
            plan = "3GB"
        elif data_choice == 2:
            rate = 750
            plan = "2GB"
        elif data_choice == 3:
            rate = 500
            plan = "1GB"
        else:
            print("Invalid data plan")
            exit()

        data_amount = int(input(f"Enter amount for {plan}: "))
        if data_amount > balance:
            print("Insufficient fund")
        elif data_amount != rate:
            print(f"Amount must be exactly {rate}")
        else:
            balance -= data_amount
            print(f"{plan} purchased successfully")
            print(f"Remaining balance is {balance}")
    
    # Borrow option
    elif select_option == 3:
        current_balance = 0
        amount_borrow = float(input("Enter amount to borrow: "))

    if amount_borrow < 100 or amount_borrow > 1000:
        print("Amount not allowed, it must be within the range 100 - 1000")
    else:
        current_balance += amount_borrow   # Add borrowed money to balance
        print(f"You have successfully borrowed {amount_borrow}")
        print(f"Your new balance is {amount}")
	
    # Check option
    if select_option == 4:
    
        if balance < 0:
            print("Error: Invalid balance state!")
    else:
        print(f"Your balance is {balance}")

    # Stop option
    if select_option == 5:
        print("Operation stopped")
else:
    print("Invalid pin, try again")













































