
USERNAME = "admin"
PASSWORD = "1234"

# Ask user for input
user = input("Enter username: ")
pwd = input("Enter password: ")

# Check credentials
if user == USERNAME and pwd == PASSWORD:
    print("Login successful! Welcome,", user)
else:
    print("Login failed. Invalid username or password.")


