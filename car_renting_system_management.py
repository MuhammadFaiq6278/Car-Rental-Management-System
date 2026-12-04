from datetime import datetime
from time import sleep

      #------------The choice main() function-------------#

def main():
    while True:
        print("\n-----------------------------------------------------------------------------------")
        print("-----------------------------------------------------------------------------------")
        print("\nYou may select one of the following:")
        print("1) List available cars")
        print("2) Rent a car")
        print("3) Return a car")
        print("4) Count the money")
        print("0) Exit")

        choice = str(input("\nWhat is your selection? \n"))

        if choice == "1":
            available_cars()
        elif choice == "2":
            rent_car()
        elif choice =="3":
            return_car()
        elif choice =="4":
            count_money()
        elif choice == "0":
            print("Goodbye!\n")
            break
        else:
            print("Invalid selection, please try again.")
            
    return choice


    #-----------Lit of available cars function----------#


def available_cars():
    print("The following cars are available:")
    rented_cars = []

    try:
        file = open("rentedVehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    
    for line in file:
        rented_cars.append(line.split(",")[0])
    file.close()

    try:
        file1 = open("vehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    for line in file1:
        car = line.strip().split(",")

        if car[0] not in rented_cars:
            print(f"* Reg. nr: {car[0]}, Model: {car[1]}, Price per day: {car[2]}")
            print(f" Properties:", end = " ")

            for property in car[3:]:
                print(property, end = " ")
            print()
                
            
    file1.close()

     #------------Renting a car function-----------------#

def rent_car():
    try:
        file1 = open("vehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    
    cars = file1.readlines()
    x = input("Give the register number of the car you want to rent: ")
    car = None
    for line in cars:
        reg = line.split(",")[0]
        if x == reg:
            car = line
            break
    file1.close()
             #Checks if the car is available.
    if car is None:
        print(f"The car {x} does not exist.")
        return

    try:
        file = open("rentedVehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found")
        return
    
    for line in file:
        rented_car = line.split(",")[0]
        if rented_car == x:                #Checks if the car is already rented.
            print("This car is already rented.")
            file.close()
            return
    file.close()
                                
    birth_date = input("Please enter your birthday in the form DD/MM/YYYY: ")
    
    try:         
        birth = datetime.strptime(birth_date, "%d/%m/%Y")   #Converts the date into datetime format.
    except ValueError:
        print("Invalid date, the birthday must be in the form DD/MM/YYYY.")
        return
    
    today = datetime.now()
    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -=1                       
    if age < 18 or age > 100:
        print("Age not allowed!")
        return

    customer = customer_exists(birth_date)
    
    if customer is None:
        first_name = input("First name: ")
        #Checking if the name format is correct (i.e. starting with Uppercase Aphabet)
        try:
            if first_name[0].isdigit():
                print("\nName format is not valid!")
                return
        except:
            print("Name not valid!")
            return
        if not first_name[0].isupper():
            print("\nName format not valid!")
            return
        last_name = input("Last name: ")
        try:
            if last_name[0].isdigit():
                print("\nName format not valid!")
                return
        except:
            print("Name not valid. Try again!")
            return
        
        if not last_name[0].isupper():
            print("\nName format not valid!")
            return
        email = input("Email: ")

        #Checking if email format is correct
        
        if email.count("@") != 1 or "." not in email.split("@")[1]:
            print("Invalid email address!")
            return
        customers(birth_date, first_name, last_name, email)
        print(f"\nHello {first_name}!")
        print(f"You rented the car {x}.")
        rented_vehicles(x, birth_date)
    else:
        first_name = customer[1]

        #Checking if the car is available and greeting the customer
        try:
            file1 = open("vehicles.txt", "r")
        except FileNotFoundError:
            print("Error: The file was not found.")
            return
        
        cars_list = file1.readlines()
        
        for line in cars_list:
            elements = line.strip().split(",")

            if elements[0] == x:
                print(f"\nHello {first_name}!")
                print(f"You rented the car {elements[0]}.")
                rented_vehicles(x, birth_date)
                break

        file1.close()

        #Checking if customer exists, so we dont have to ask further personal details

def customer_exists(birth_date):
    try:
        file = open("customers.txt", "r")
    except FileNotFoundError:
        print("Error: File was not found.")
        return

    for line in file:
        dt = line.strip().split(",")
        
        if dt[0] == birth_date:
            file.close()
            return dt      
    file.close()
    return None

        #Adding new customers to the file.

def customers(birth_date, first_name, last_name, email):
    print("\nAdding customer......")
    sleep(1)
    try:
        file = open("customers.txt", "a")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    
    file.write(f"{birth_date},{first_name},{last_name},{email}\n")
    file.close()

        #Adding the rented vehicle to the "rentedVehicles.txt" file

def rented_vehicles(registration_number, birth_date):
    try:
        file = open("vehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    
    current_date_time = datetime.now().strftime("%d/%m/%Y %H:%M")
    for line in file:
        element = line.strip().split(",")[0]
        if element == registration_number:
            try:
                file2 = open("rentedVehicles.txt", "a")
            except FileNotFoundError:
                print("Error: The file was not found.")
                return
            file2.write(f"{registration_number},{birth_date},{current_date_time}\n")
            file2.close()
            break
    file.close()


     #----------Returning the car----------#


def return_car():        
    reg_num = input("Enter the registration number of the car you want to return:\n")
    try:
        file = open("rentedVehicles.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return
    
    lines = file.readlines()

    found = False
    
    for line in lines:
       car = line.strip().split(",")
           
       if car[0] == reg_num:
           birth_date = car[1]
           start_date = car[2]
           lines.remove(line)
           found = True
           break
    file.close()

    try:
        file1 = open("rentedVehicles.txt", "w")
    except FileNotFoundError:
        print("Error: The file was not found.")
        return

    file1.writelines(lines)
    file1.close()
    
         #Calculate the price of the renting
    
    if found:
        start = datetime.strptime(start_date, "%d/%m/%Y %H:%M")
        return_time = datetime.now()
        difference = return_time - start
        days = difference.days

        if difference.seconds > 0:
            days += 1

        if days == 0:
            days = 1

        try:
            file = open("vehicles.txt", "r")
        except FileNotFoundError:
            print("Error: The file was not found.")
            return

        for line in file:
            car = line.strip().split(",")

            if car[0] == reg_num:
                daily_rate = int(car[2])
                break
        file.close()

        cost = days * daily_rate
        
        try:
            file = open("transactions.txt", "a")
        except FileNotFoundError:
            print("Error: The file was not found.")
            return
        
        file.write(f"{reg_num},{birth_date},{start_date},{return_time.strftime('%d/%m/%Y %H:%M')},{days},{cost:.2f}\n")
        file.close()

        
        print(f"The rent lasted {days} days and the cost is {cost:.2f} euros.")
    else:
        print("This car is not rented. Enter the correct car registration number!")


     #----------Count the total money in the transaction file.----------#


def count_money():   
    total_money = 0

    try:
        file = open("transactions.txt", "r")
    except FileNotFoundError:
        print("Error: The file was not found")
        return

    for line in file:
        daily_rate = line.strip().split(",")[5]  #The price in in index 5 in the file.
        total_money += float(daily_rate)         #Adds the money from every line.
    file.close()
    print(f"The total amount of money is {total_money:.2f} euros.")

    

main()
