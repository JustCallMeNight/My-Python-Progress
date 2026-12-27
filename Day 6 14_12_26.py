#Day6 nested-if
"""
username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin":
    if password == "1234":
        print("Access granted")
        service = input("Enter service number (1-2): ")
        if service == "1":
            print("Withdraw service")
        elif service == "2":
            print("Deposit service")
        else:
            print("Invalid service number")  
    else:
        print("Access denied: Incorrect password")
else:
    print("Access denied: Incorrect username")
    """

#Match statement
"""
service = input("Enter service number (1-3): ")
match service:
    case "1":print("withdraw")
    case "2":print("deposit")
    case "3":print("balance remaining")
    case "":print("invalid service number")
    """

#while loop/for loop
"""
counter = 0
while counter < 5:
  counter+=1
  print("Watermelon")
print("while loop ended")
"""

for counter in range(10,-1,-1):
    print(counter)
