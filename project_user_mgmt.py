#Wonda Lee 00350431
#Project Assignment user mgmt system
#Programming for IT, Week 13
#references: textbook (https://openstax.org/books/introduction-python-programming/) 
 

import random   #Chapt 7 Modules

'''#Chapt 7 Help on modules
The random and statistics modules are useful for running scientific experiments. You can become familiar with these two modules by skimming their documentation.
Open a Python shell on your computer, or use the one at python.org/shell. Type the following lines, one at a time, into the shell.
help(random)'''

# #load user_data.txt into a dictionary called user_dict at the start of the program
def load_user_data(filename="user_data.txt"):   #Chapt 6 and 14 Defining Functions and File Handling
    user_dict = {}   #refer to menu assignment #initialize dictionary to hold totals
    file = open(filename, "r") #Chapt 14 Files #function reads data from user_data.txt and puts it into a dictionary.
    for line in file:  #ref menu assignment  #reads each line in the file #loops
                line = line.strip()   #Chapt 6, 8 Strings #seperate by colon 
        # Read each line, split the username and password with the colon
                if line:  #Chapt 4 Decisions/Conditionals #use for loop to iterate through each line in contents
                    username, password = line.split(":")   #Chapt 3.1 and 8: Strip and Split exercise
                    user_dict[username] = password   #Chapt 10 Dictionaries #store them as key-value pairs in the user dictionary
    file.close() 
    return user_dict   #return statement return the dictionary containing username/password pairs


'''# Keep reading/storing input until a blank line. chap 8 lunch order example
food = []
while True:
    line = input()
    if line == "":
        break
    food.append(line)

# Repeat back the order, separated by commas.
if len(food) == 0:
    print("You ordered nothing")
elif len(food) == 1:
    print("You ordered", food[0])
elif len(food) == 2:
    print("You ordered", food[0], "and", food[1])
else:
    food[-1] = "and " + food[-1]
    print("You ordered", ", ".join(food))
'''

def save_user_data(user_dict, filename="user_data.txt"): #define function
    with open(filename, "w") as f: #open file to write #function reads data from the dictionary and saves it as the user_data.txt
        for username, password in user_dict.items():  #loop through dictionary items #chapt 5 for loops #chapt 10 dictionaries
            f.write(username + ":" + password + "\n") ##for each entry in the dictionary,  write username and password to file
            # f.write(f"{username}:{password}\n") #in the format username:password


def create_username(): #define function  #Chapt 6
    first_name = input("Enter first name: ") #Ask user for first name
    last_name = input("Enter last name: ") #Ask user for last name
    first_initial = first_name[0].lower()   #Create first initial using first letter of first name  index 0 lowercase
    last_name = last_name.lower() #same for last name lowercase
    random_digits = str(random.randint(1000, 9999))   #Generate random 4 digit number between 1000 and 9999 convert to string
    return first_initial + last_name + random_digits   #Return username put together

#def create_username(first_name, last_name): #chapter 6.1 defining functions
 #   first_initial = first_name[0].lower() #get first initial and convert to lowercase
  #  last_name = last_name.lower() #convert last name to lowercase
   # random_digits = str(random.randint(1000, 9999)) #generate random 4-digit number as string
    #return first_initial + last_name + random_digits #concatenate to form username

'''Chapter 6 Import module for generating digits

import random #chapter 6

# Define function
#part 5
def generate_username(first_name, last_name):
    random_number = random.randint(100, 999)  # Generate random number
    username = (first_name[0] + last_name + str(random_number)).lower()  # create a username
    return username #back to user


6- Write a program that asks the user for their first and second name, 
calls your functions and prints the results

# Part 6- Ask user for first and last name

first = input("Enter your first name: ")
last = input("Enter your last name: ")

# Call function and print reult
new_username = generate_username(first, last)
print("Your new username is:", new_username)

'''
#def get_username(): #chapter 6.1 defining functions
 #   first_name = input("Enter first name: ") #prompt user for first name
  #  last_name = input("Enter last name: ") #prompt user for last name
   # return create_username(first_name, last_name) #call create_username function to generate username


def get_username():  #define function  
    return input("Enter username: ").strip().lower() #Get username from user strip spaces and lowercase
#chapt 8 strings strip and lower

'''reference class assignment problem set 2 and 3'''

def test_valid_password(password): #define function
    if len(password) == 7 and all(ch not in "!@$:?" for ch in password): #Check length and special characters
        return True #Return true if valid
    return False #Return false if not valid

'''
# Part 1-2: Password NO special characters
def test_password_exclude():
    password = input("Enter a password that does NOT contain these characters: @, #, $, %, ^, &, *: ")
    special_characters = ['@', '#', '$', '%', '^', '&', '*']
    while any(char in password for char in special_characters):
        print("Please Try Again!")
        password = input("Enter a password that does NOT contain these characters: @, #, $, %, ^, &, *: ")

# Part 3 noted below 4- shared function 
# Part 4: Password WITH special character (part 3 for shared function follows)

def test_password_require():
    password = input("Enter a password that MUST contain at least one of these characters: @, #, $, %, ^, &, *: ")
    special_characters = ['@', '#', '$', '%', '^', '&', '*']
    while not any(char in password for char in special_characters):
        print("Please Try Again!")
        password = input("Enter a password that MUST contain at least one of these characters: @, #, $, %, ^, &, *: ")
    return password
'''

#
def encrypt_password(password):  #define function  
    password = password.lower()  #Convert password to lowercase
    #if len(password) <= 2:  
    if len(password) < 2:  #Check length
        return password #Return password if too short
    # Swap first and last
    password = password[-1] + password[1:-1] + password[0]  #Swap first and last characters
    #password = password[-] + password[-1:1] + password[0]   
    # password = password[-1] + password[1:-1] + password[0]
    password = password.replace('a', '@').replace('s', '$')
    password = password.replace("i", "!").replace("a", "@").replace("s", "$").replace("j", "?") #Substitute characters
    return password #Return encrypted password

'''# Part 3: Secret password function
def make_secret_password(password):
    if len(password) >= 2:
        password = password[-1] + password[1:-1] + password[0]
    password = password.replace('a', '@').replace('s', '$')
    print("Your secret password:", password)
# Run in order
clean_password_1 = test_password_exclude()
make_secret_password(clean_password_1)
print("\nSecond password test...\n")
clean_password_2 = test_password_require()
make_secret_password(clean_password_2)'''

def get_password(): #define function
    while True:  #Loop until valid password
        passw1 = input("Enter a new password (7 chars, no !@$:?): ") #Get password from user
        passw2 = input("Re-enter your password: ") #ask to re-enter password
        if passw1 == passw2 and test_valid_password(passw1):  #Check if passwords match and valid 
            return passw1
        else: #If not valid, print message
            print("Error, try again!") 

def update_password(user_data, username): #define function
    new_pw = get_password()  #Get new password from user
    encrypted_pw = encrypt_password(new_pw) #Encrypt new password
    user_data[username] = encrypted_pw #Update password in user data dictionary Chapt 9
    save_user_data(user_data) #Save updated user data #chaptr 14
    print("Yay! Password updated!")
    write_to_log(username, "Ok") #Log password update


def add_user(user_data): #define function
    username = create_username() #Get new username
    password = get_password() #Get new password
    encrypted_pw = encrypt_password(password) #Encrypt password
    user_data[username] = encrypted_pw #Add new user to user data dictionary Chapt 9
    save_user_data(user_data) #Save updated user data
    write_to_log(username, "New User") #Log new user creation
    print("Your New Userame:", username)


def check_user(user_data): #define function
    username = get_username() #Get username from user
    password = input("Enter password: ") #Get password from user
    encrypted_pw = encrypt_password(password) #Encrypt password
    if username in user_data and user_data[username] == encrypted_pw: #Check if username and password match
        write_to_log(username, "Ok")
        return True, username #Return success and username
    else: #If not match
        write_to_log(username, "Bad Pass") #Log bad password attempt
        return False, None 


def write_to_log(username, status, filename="log.txt"): #define function
    with open(filename, "a") as f: #Open log file to append #cvhapt 14
        f.write(username + ": " + status + "\n") #Write log entry


def print_log(filename="log.txt"):   
    file = open(filename, "r")   # Open log file to read #Chapter 14 Files
    for line in file:  # Loop through each line #Chapter 3 Loops
        print(line.strip())  # Print log entry #Chapter 6 Strings
    file.close()  # Close file #


def display_main_menu(): #  define function
    print("Main Menu Options:") #menu for user not logged in
    print("1: Registered Users Login") #to register       
    print("2: To Register As New User")  #to login
    print("3: Never Mind!") #escape option


def display_user_menu(): 
    print("User Menu Options:")   #menu for users logged in 
    print("1: View Log File History") #view log file history
    print("2: Update Password") #update password
    print("3: Save and Exit") #save and exit


def main():   
    user_data = load_user_data()  #Load user data from file
    logged_in = False #User login status
    username = None #Current username

    option = ""  #setting 'option' variable to empty string
    while option != "3": #Loop until user chooses to exit
        if not logged_in: #If not logged in
            display_main_menu() 
            option = input("Select an option above: ").strip() #Get user option
            if option == "1": #If registered user login
                success, username = check_user(user_data) #Check user login
                logged_in = success #Update login status
            elif option == "2": #If new user
                add_user(user_data) #Add new user
            elif option == "3": #If exit
                save_user_data(user_data) #Save user data
                print("bye!")
        else: #If logged in
            display_user_menu()     
            option = input("Select an option above: ").strip() #Get user option
            if option == "1": #If view log file history
                print_log()
#            elif option == "2":
 #               update_password(user_data, username) #Update user password
            elif option == "2": #If update password
                update_password(user_data, username) #Update user password
            elif option == "3": #If save and exit
                save_user_data(user_data) #Save user data
                print("bye!")

# Run the program
main()


'''
# Part 3: Secret password function

def make_secret_password(password):
    if len(password) >= 2:
        password = password[-1] + password[1:-1] + password[0]
    password = password.replace('a', '@').replace('s', '$')
    print("Your secret password:", password)

# Run in order
clean_password_1 = test_password_exclude()
make_secret_password(clean_password_1)

print("\nSecond password test...\n")

clean_password_2 = test_password_require()
make_secret_password(clean_password_2)
'''






