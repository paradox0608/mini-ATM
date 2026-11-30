account = {
    "name": "Anjali",
    "balance": 75000,
    "pin": "1111",
    "type": "savings account"
}

MAX_PIN_ATTEMPTS = 3


def read_amount():
    raw = input("Enter your amount: ")
    try:
        return int(raw)
    except ValueError:
        print("Invalid amount")
        return None


def authenticate():
    for attempt in range(MAX_PIN_ATTEMPTS):
        pin = input("Enter your pin: ")
        if pin == account["pin"]:
            return True
        print(f"Invalid PIN ({MAX_PIN_ATTEMPTS - attempt - 1} attempts left)")
    return False


def check_balance():
    print("YOUR BALANCE IS", account["balance"])


def deposit():
    amount = read_amount()
    if amount is None:
        return

    if amount > 0:
        account["balance"] += amount
        print("Money deposited successfully")
        print("NEW BALANCE:", account["balance"])
    else:
        print("Invalid amount")


def withdraw():
    amount = read_amount()
    if amount is None:
        return

    if amount <= 0:
        print("Invalid amount")
    elif amount > account["balance"]:
        print("Insufficient amount")
    else:
        account["balance"] -= amount
        print("COLLECT YOUR CASH")
        print("NEW BALANCE:", account["balance"])


def account_details():
    print("\nACCOUNT NAME:", account["name"])
    print("ACCOUNT BALANCE:", account["balance"])
    print("ACCOUNT TYPE:", account["type"])


def change_pin():
    current = input("Enter your current PIN: ")
    if current != account["pin"]:
        print("Incorrect PIN")
        return

    new_pin = input("Enter your new 4-digit PIN: ")
    if not (new_pin.isdigit() and len(new_pin) == 4):
        print("PIN must be exactly 4 digits")
        return

    if new_pin == account["pin"]:
        print("New PIN must be different from the current PIN")
        return

    confirm = input("Confirm your new PIN: ")
    if confirm != new_pin:
        print("PINs do not match")
        return

    account["pin"] = new_pin
    print("PIN changed successfully")


def show_menu():
    print("\n**** ATM MENU ****")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Account Details")
    print("5. Change PIN")
    print("6. EXIT")


def main():
    print("=== MINI ATM ===")

    if not authenticate():
        print("Access denied")
        return

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            account_details()
        elif choice == "5":
            change_pin()
        elif choice == "6":
            print("THANK YOU")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
