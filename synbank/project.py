import json
import os

users_file = "users.json"



def load_users():
    if os.path.exists(users_file):
        with open(users_file, "r") as file:
            return json.load(file)

    return {}


users = load_users()


def save_users():
    with open(users_file, "w") as file:
        json.dump(users, file, indent=4)


def deposit(balance, amount):
    return balance + amount



def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient funds")

    return balance - amount



def transfer(sender_balance, amount):
    if amount > sender_balance:
        raise ValueError("Insufficient funds")

    return sender_balance - amount


def menu():
    while True:
        print("========================")
        print("       SYNKBANK         ")
        print("========================")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        try:
            choice = int(input("Choose an option: "))

            match choice:
                case 1:
                    register()

                case 2:
                    login()

                case 3:
                    print("Goodbye!")
                    break

                case _:
                    print("Invalid option")

        except ValueError:
            print("Please enter a valid number")


def register():
    username = input("Username: ")

    if username in users:
        print("Username already exists")
        return

    password = input("Password: ")

    users[username] = {
        "password": password,
        "balance": 0,
        "history": []
    }

    save_users()

    print("Account created successfully!")



def login():
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]["password"] == password:
        print("Login successful!")
        user_menu(username)

    else:
        print("Invalid username or password")



def user_menu(username):
    while True:
        print("========================")
        print(f"   WELCOME {username.upper()} ")
        print("========================")
        print("1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. History")
        print("6. Logout")

        try:
            user_choice = int(input("Choose an option: "))

            match user_choice:

                case 1:
                    print(f"Your balance is ${users[username]['balance']}")

                case 2:
                    amount = float(input("Deposit amount: "))

                    users[username]["balance"] = deposit(
                        users[username]["balance"],
                        amount
                    )

                    users[username]["history"].append(
                        f"Deposited ${amount}"
                    )

                    save_users()

                    print("Deposit successful!")
                    print(f"New balance: ${users[username]['balance']}")

                case 3:
                    amount = float(input("Withdraw amount: "))

                    try:
                        users[username]["balance"] = withdraw(
                            users[username]["balance"],
                            amount
                        )

                        users[username]["history"].append(
                            f"Withdrew ${amount}"
                        )

                        save_users()

                        print("Withdraw successful!")
                        print(f"New balance: ${users[username]['balance']}")

                    except ValueError:
                        print("Insufficient funds")

                case 4:
                    receiver = input("Transfer to: ")

                    if receiver not in users:
                        print("User not found")
                        continue

                    amount = float(input("Amount: "))

                    try:
                        users[username]["balance"] = transfer(
                            users[username]["balance"],
                            amount
                        )

                        users[receiver]["balance"] += amount

                        users[username]["history"].append(
                            f"Transferred ${amount} to {receiver}"
                        )

                        users[receiver]["history"].append(
                            f"Received ${amount} from {username}"
                        )

                        save_users()

                        print("Transfer successful!")

                    except ValueError:
                        print("Insufficient funds")

                case 5:
                    print("\n===== TRANSACTION HISTORY =====")

                    if len(users[username]["history"]) == 0:
                        print("No transactions yet")

                    else:
                        for item in users[username]["history"]:
                            print(item)

                case 6:
                    print("Logging out...")
                    break

                case _:
                    print("Invalid option")

        except ValueError:
            print("Please enter a valid number")



def main():
    menu()


if __name__ == "__main__":
    main()

