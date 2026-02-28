correct_user = "admin"
correct_pin = "1234"

attempts = 3

while attempts > 0:
    user = input("Enter username: ")
    pin = input("Enter PIN: ")

    if user == correct_user and pin == correct_pin:
        print("Access granted.")
        print("LOG: Successful login.")
        break
    else:
        attempts -= 1
        print("Access denied.")
        print("Attempts left:", attempts)

if attempts == 0:
    print("Account locked.")
    print("LOG: Too many failed attempts.")
h