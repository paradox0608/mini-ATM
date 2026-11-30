# Mini ATM (Python)

A beginner-friendly command-line ATM simulator built with Python. It mimics basic ATM operations using a dictionary to store account data and a menu-driven interface.

## Features

- PIN authentication with a limit of 3 attempts
- Check account balance
- Deposit money (with input validation)
- Withdraw money (blocks insufficient balance and invalid amounts)
- View account details (name, balance, account type)
- Change PIN (requires current PIN, 4-digit validation, and confirmation)
- Handles invalid input without crashing

## Concepts Used

- Dictionaries
- Loops (`for`, `while`)
- Conditional statements
- Functions and a `main()` entry point
- Exception handling (`try` / `except`)
- User input and formatted output

## Getting Started

**Requirements:** Python 3.6 or higher

```bash
git clone https://github.com/paradox0608/mini-ATM.git
cd mini-ATM
python atm.py
```

On Mac/Linux, you may need `python3 atm.py` instead.

## Demo Credentials

- **PIN:** `1111`

> Note: This project is for learning purposes only. It is not meant for real banking use.

## Sample Output

```
=== MINI ATM ===
Enter your pin: 1111

**** ATM MENU ****
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Account Details
5. Change PIN
6. EXIT
Enter your choice: 1
YOUR BALANCE IS 75000
```

## Future Improvements

- Save account data to a file or database
- Support multiple accounts
- Add transaction history

## License

This project is licensed under the [MIT License](LICENSE).

## Author

Anjali ([@paradox0608](https://github.com/paradox0608))
