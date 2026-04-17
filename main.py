def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("users.txt", "a") as f:
        f.write(f"{username},{password}\n")

    print("User registered successfully!")


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("users.txt", "r") as f:
        users = f.readlines()

    for user in users:
        u, p = user.strip().split(",")
        if u == username and p == password:
            print("Login successful!")
            return

    print("Invalid credentials!")


def main():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


main()
