# SynBank

#### Video Demo: <https://youtu.be/3cgrByYX1wU>

#### Description:

SynkBank is a terminal-based banking system developed in Python as the final project for CS50P, Harvard University's Introduction to Programming with Python.

The goal of this project was to simulate a simple banking environment directly in the terminal while practicing important programming concepts such as functions, loops, conditionals, dictionaries, file handling, error handling, JSON storage, and testing with pytest.

Users can create accounts, log into existing accounts, deposit money, withdraw money, transfer funds to other users, and view their transaction history.

All account information is stored in a JSON file (`users.json`), allowing user data to persist even after the program is closed. This means that balances, passwords, and transaction history remain saved between executions of the application.

When the application starts, the user is presented with a simple main menu where they can either register a new account, log into an existing account, or exit the program. After logging in successfully, users gain access to the banking dashboard where all banking operations can be performed.

The dashboard includes options to:

* Check account balance
* Deposit money
* Withdraw money
* Transfer money to another user
* View transaction history
* Logout from the account

One of the main goals of this project was to create a realistic terminal-based system while keeping the code organized and easy to understand. Instead of building a graphical user interface, I intentionally focused on backend logic and Python fundamentals. This allowed me to practice core programming concepts more deeply.

The `project.py` file contains the entire application logic, including authentication, menus, balance management, transaction handling, JSON storage, and user interaction.

The `test_project.py` file contains automated unit tests using pytest. These tests verify that important functions such as `deposit`, `withdraw`, and `transfer` work correctly. The tests also confirm that invalid operations, such as withdrawing more money than available in the balance, correctly raise errors.

The `users.json` file acts as a lightweight database for the application. It stores usernames, passwords, balances, and transaction history using dictionaries converted into JSON format.

The `requirements.txt` file contains the external dependency required for the project, which is pytest.

## Features

* User registration system
* Login authentication
* Account balance tracking
* Deposit functionality
* Withdraw functionality
* Money transfer between users
* Transaction history
* Persistent storage using JSON
* Error handling for invalid inputs and insufficient funds
* Unit testing with pytest

## Project Structure

```text
project.py
    Main application file containing all banking logic.

test_project.py
    Contains unit tests for the banking functions.

users.json
    Stores user accounts, balances, and transaction history.

requirements.txt
    Lists required external dependencies.
```

## Design Choices

I chose to create a command-line banking system because it combines multiple important programming concepts into one practical project.

Instead of creating a graphical interface, I focused on building a clean and functional terminal application. This allowed me to prioritize the backend logic and structure of the program.

The application uses dictionaries to manage user information and JSON for persistent storage. Functions such as `deposit`, `withdraw`, and `transfer` were separated to make the code cleaner and easier to test.

I also implemented transaction history to make the banking system feel more realistic.

Another design choice was separating banking operations into individual functions. This made the code more modular, easier to maintain, and significantly easier to test with pytest.

I also implemented basic error handling to prevent the application from crashing when invalid input is entered by the user.

## Testing

The project includes automated tests using pytest.

The following functions are tested:

* deposit
* withdraw
* transfer

The tests verify both valid and invalid operations.

To run the tests:

pytest test_project.py

To run the application:

python project.py

## Credits

This project was developed by Daniel Cardoso as a final project for CS50P.
