import json
import random
import string
from pathlib import Path


class Bank:

    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("Database file not found. Creating new database...")
    except Exception as err:
        print(f"An exception occurred: {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __account(cls):
        alpha = random.choices(string.ascii_letters, k=4)
        num = random.choices(string.digits, k=5)
        spchar = random.choices("!@#$%^&*", k=3)

        acc = alpha + num + spchar
        random.shuffle(acc)

        return "".join(acc)

    # ---------------- CREATE ACCOUNT ----------------
    def createaccount(self):

        info = {
            "name": input("Tell your name: "),
            "age": int(input("Tell your age: ")),
            "email": input("Tell your email: "),
            "pin": int(input("Tell your 4-digit pin: ")),
            "AccountNo": Bank.__account(),
            "Balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("Sorry, you cannot create an account.")

        else:
            print("\nAccount created successfully!")

            for key, value in info.items():
                print(f"{key}: {value}")

            Bank.data.append(info)
            Bank.__update()

            print("\nPlease note down your Account Number!")

    # ---------------- DEPOSIT ----------------
    def depositmoney(self):

        accnumber = input("Enter your Account Number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo'] == accnumber and i['pin'] == pin
        ]

        if not userdata:
            print("No matching account found.")

        else:
            amount = int(input("Enter deposit amount: "))

            if not (0 < amount <= 10000):
                print("Invalid amount. Deposit must be between 1 and 10000.")

            else:
                userdata[0]['Balance'] += amount
                Bank.__update()

                print("Amount Deposited Successfully!")

    # ---------------- WITHDRAW ----------------
    def withdrawmoney(self):

        accnumber = input("Enter your Account Number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo'] == accnumber and i['pin'] == pin
        ]

        if not userdata:
            print("Account not found.")

        else:
            amount = int(input("Enter withdrawal amount: "))

            if userdata[0]['Balance'] < amount:
                print("Insufficient balance.")

            else:
                userdata[0]['Balance'] -= amount
                Bank.__update()

                print("Withdrawal Successful!")

    # ---------------- SHOW DETAILS ----------------
    def showdetails(self):

        accnumber = input("Enter Account Number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo'] == accnumber and i['pin'] == pin
        ]

        print("\nYour information:\n")

        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    # ---------------- UPDATE DETAILS ----------------
    def Updatedetails(self):

        accnumber = input("Enter Account Number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo'] == accnumber and i['pin'] == pin
        ]

        if userdata == False:
            print("No such user found")

        else:
            print("You cannot change the age")
            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("Please tell new name or press enter: "),
                "email": input("Enter new Email: "),
                "pin": input("Enter new pin or press enter to skip: ")
            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']

            if newdata["email"] == "":
                newdata["email"] = userdata[0]["email"]

            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]["pin"]

            newdata['age'] = userdata[0]['age']
            newdata['Balance'] = userdata[0]['Balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()

            print("Details updated successfully")

    # ---------------- DELETE ACCOUNT ----------------
    def Delete(self):

        accnumber = input("Enter Account Number: ")
        pin = int(input("Enter PIN: "))

        userdata = [
            i for i in Bank.data
            if i['AccountNo'] == accnumber and i['pin'] == pin
        ]

        if userdata == False:
            print("Sorry no such data exist")

        else:
            check = input(
                "Press Y if you actually want to delete the account or press N: "
            )

            if check == 'n' or check == 'N':
                print("Bypassed")

            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)

                print("Account deleted successfully")

                Bank.__update()


# ---------------- MAIN MENU ----------------

user = Bank()

print("""
=========================
 BANKING SYSTEM
=========================
1. Create Account
2. Deposit Money
3. Withdraw Money
4. Show Account Details
5. Update Details
6. Delete
""")

choice = int(input("Enter your choice: "))

if choice == 1:
    user.createaccount()

if choice == 2:
    user.depositmoney()

if choice == 3:
    user.withdrawmoney()

if choice == 4:
    user.showdetails()

if choice == 5:
    user.Updatedetails()

if choice == 6:
    user.Delete()