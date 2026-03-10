# import streamlit as st
# from Sher import Bank   # your file name where Bank class is stored

# user = Bank()

# st.title("🏦 Banking System")

# menu = [
#     "Create Account",
#     "Deposit Money",
#     "Withdraw Money",
#     "Show Details",
#     "Update Details",
#     "Delete Account"
# ]

# choice = st.sidebar.selectbox("Select Operation", menu)

# # ---------------- CREATE ACCOUNT ----------------
# if choice == "Create Account":
#     st.subheader("Create New Account")

#     name = st.text_input("Enter Name")
#     age = st.number_input("Enter Age", min_value=1)
#     email = st.text_input("Enter Email")
#     pin = st.text_input("Enter 4 digit PIN", type="password")

#     if st.button("Create Account"):
#         info = {
#             "name": name,
#             "age": age,
#             "email": email,
#             "pin": int(pin),
#             "AccountNo": Bank._Bank__account(),
#             "Balance": 0
#         }

#         if age < 18 or len(pin) != 4:
#             st.error("Age must be 18+ and PIN must be 4 digits")
#         else:
#             Bank.data.append(info)
#             Bank._Bank__update()
#             st.success("Account Created Successfully!")
#             st.write(info)

# # ---------------- DEPOSIT ----------------
# elif choice == "Deposit Money":
#     st.subheader("Deposit Money")

#     acc = st.text_input("Account Number")
#     pin = st.text_input("PIN", type="password")
#     amount = st.number_input("Amount", min_value=1)

#     if st.button("Deposit"):
#         userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

#         if not userdata:
#             st.error("Account not found")
#         else:
#             userdata[0]['Balance'] += amount
#             Bank._Bank__update()
#             st.success("Money Deposited Successfully")

# # ---------------- WITHDRAW ----------------
# elif choice == "Withdraw Money":
#     st.subheader("Withdraw Money")

#     acc = st.text_input("Account Number")
#     pin = st.text_input("PIN", type="password")
#     amount = st.number_input("Amount", min_value=1)

#     if st.button("Withdraw"):
#         userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

#         if not userdata:
#             st.error("Account not found")
#         else:
#             if userdata[0]['Balance'] < amount:
#                 st.error("Insufficient Balance")
#             else:
#                 userdata[0]['Balance'] -= amount
#                 Bank._Bank__update()
#                 st.success("Withdrawal Successful")

# # ---------------- SHOW DETAILS ----------------
# elif choice == "Show Details":
#     st.subheader("Account Details")

#     acc = st.text_input("Account Number")
#     pin = st.text_input("PIN", type="password")

#     if st.button("Show"):
#         userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

#         if not userdata:
#             st.error("Account not found")
#         else:
#             st.write(userdata[0])

# # ---------------- UPDATE DETAILS ----------------
# elif choice == "Update Details":
#     st.subheader("Update Account Details")

#     acc = st.text_input("Account Number")
#     pin = st.text_input("PIN", type="password")

#     newname = st.text_input("New Name")
#     newemail = st.text_input("New Email")
#     newpin = st.text_input("New PIN")

#     if st.button("Update"):
#         userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

#         if not userdata:
#             st.error("Account not found")
#         else:
#             if newname:
#                 userdata[0]['name'] = newname
#             if newemail:
#                 userdata[0]['email'] = newemail
#             if newpin:
#                 userdata[0]['pin'] = int(newpin)

#             Bank._Bank__update()
#             st.success("Details Updated Successfully")

# # ---------------- DELETE ----------------
# elif choice == "Delete Account":
#     st.subheader("Delete Account")

#     acc = st.text_input("Account Number")
#     pin = st.text_input("PIN", type="password")

#     if st.button("Delete"):
#         userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

#         if not userdata:
#             st.error("Account not found")
#         else:
#             Bank.data.remove(userdata[0])
#             Bank._Bank__update()
#             st.success("Account Deleted Successfully")


import streamlit as st
from lib import Bank

user = Bank()

st.title("🏦 Banking System")

menu = [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Show Details",
    "Update Details",
    "Delete Account"
]

choice = st.sidebar.selectbox("Select Operation", menu)

# ---------------- CREATE ACCOUNT ----------------
if choice == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1)
    email = st.text_input("Enter Email")
    pin = st.text_input("Enter 4 digit PIN", type="password")

    if st.button("Create Account"):

        if age < 18 or len(pin) != 4:
            st.error("Age must be 18+ and PIN must be 4 digits")

        else:

            info = {
                "name": name,
                "age": age,
                "email": email,
                "pin": int(pin),
                "AccountNo": Bank._Bank__account(),
                "Balance": 0
            }

            Bank.data.append(info)
            Bank._Bank__update()

            st.success("Account Created Successfully")
            st.write(info)

# ---------------- DEPOSIT ----------------
elif choice == "Deposit Money":

    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):

        userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

        if not userdata:
            st.error("Account not found")

        else:
            userdata[0]['Balance'] += amount
            Bank._Bank__update()

            st.success("Money Deposited Successfully")

# ---------------- WITHDRAW ----------------
elif choice == "Withdraw Money":

    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):

        userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

        if not userdata:
            st.error("Account not found")

        else:

            if userdata[0]['Balance'] < amount:
                st.error("Insufficient Balance")

            else:
                userdata[0]['Balance'] -= amount
                Bank._Bank__update()

                st.success("Withdrawal Successful")

# ---------------- SHOW DETAILS ----------------
elif choice == "Show Details":

    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):

        userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

        if not userdata:
            st.error("Account not found")

        else:
            st.write(userdata[0])

# ---------------- UPDATE DETAILS ----------------
elif choice == "Update Details":

    st.subheader("Update Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    newname = st.text_input("New Name")
    newemail = st.text_input("New Email")
    newpin = st.text_input("New PIN")

    if st.button("Update"):

        userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

        if not userdata:
            st.error("Account not found")

        else:

            if newname:
                userdata[0]['name'] = newname

            if newemail:
                userdata[0]['email'] = newemail

            if newpin:
                userdata[0]['pin'] = int(newpin)

            Bank._Bank__update()

            st.success("Details Updated Successfully")

# ---------------- DELETE ACCOUNT ----------------
elif choice == "Delete Account":

    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):

        userdata = [i for i in Bank.data if i['AccountNo'] == acc and i['pin'] == int(pin)]

        if not userdata:
            st.error("Account not found")

        else:
            Bank.data.remove(userdata[0])
            Bank._Bank__update()

            st.success("Account Deleted Successfully")