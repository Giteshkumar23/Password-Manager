import random
import string

passwords =  {}

try:
    with open("passwords.txt" , "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

print(generate_password())
    
    
while True:
    print("\n----- PASSWORD MANAGER -----")
    print("1. save password")
    print("2. View password")
    print("3. Generate password")
    print("4. Exit")

    choice = input("Enter your choice: ")
    
    if choice == "1":
        site = input("enter Website: ")
        pwd = input("enter password: ")
        
        passwords[site] = pwd
        
        with open("passwords.txt","a")as file:
            file.write(f"{site}:{pwd}\n")
            
        print("Saved!")
        
        
    elif choice == "2":
        if not passwords:
            print("No data!")
        else:
            for site, pwd in passwords.items():
                print(site, ":" , pwd)
                
    elif choice == "3":
        pwd = generate_password()
        print("Generated Password:", pwd)

        save = input("Do you want to save it? (y/n): ")

        if save.lower() == "y":
            site = input("Enter website: ")
            passwords[site] = pwd

            with open("password.txt", "a") as file:
                file.write(f"{site}:{pwd}\n")

            print("Password Saved!")
        
    elif choice == "4":
        print("ok bye..")
        break
            
            
    else:
        print("Invalid choice! Please try again.")
