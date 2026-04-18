def validate_login(username, password):
    if len(username) < 5:
        print("Error: Username must be at least 5 characters")
        return False
    if len(password) < 8:
        print("Error: Password must be at least 8 characters")
        return False
    
    result = False

    for char in str(password):
        if char.isdigit():
            result = True
            break
    if not result:
        print("Error: Password must contain at least one digit")
        return False
    
    print("Login successful")

            
username = input("Enter Username: ")
password = input("Enter Password: ")
validate_login(username, password)