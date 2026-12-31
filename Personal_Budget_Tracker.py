import json

# Finds (number of) days in the month that the user specified. Accounts for leap years where febuary would go to 29 days.
def count_DIM(M, Y):
    if M in (1, 3, 5, 7, 8, 10, 12):
        return 31
    elif M in (4, 6, 9, 11):
        return 30
    elif M == 2:
        is_leap = (Y % 4 == 0 and Y % 100 != 0) or (Y % 400 == 0)
        return 29 if is_leap else 28
    return 0

# Program must write the data to a json file, to make some sort of log that new events can be added to.
# It will add new logs in the order that the user places them for convenience.
def json_write(log):
    with open("tracker_log.json", "a") as f:
        f.write(json.dumps(log) + "\n")

# (User_Data) Is the main program that contains all the other functions and contains the tracked user data.
def U_DATA():
    days_bool = "Y"
    date = ""
    while days_bool == "Y":
        LOI = []
        total = 0.0

        # Finding the year number and making sure the user inputs a correct value.
        Y = 0
        while True:
            try:
                Y = int(input("Enter the year: "))
                break
            except ValueError:
                print("Please enter a valid whole number.")
        
        # Finding the month number and making sure the user inputs a correct value.
        M = 0
        while M > 12 or M < 1:
            try:
                M = int(input("Enter the month number: "))
            except ValueError:
                print("Please enter a valid whole number.")
                continue
            if M > 12 or M < 1:
                print("Please input a number between and including 1 -> 12")

        # Finding the day number and making sure the user inputs a correct value.
        D = 0
        DIM = count_DIM(M, Y)
        while D < 1 or D > DIM:
            try:
                D = int(input("Enter the day of the month: "))
            except ValueError:
                print("Please enter a valid number for the day.")
                continue
            if D < 1 or D > DIM:
                print(f"Please enter a number between and including 1 -> {DIM}")

        # Putting together a system to create a log of one event.
        date = f"{D}/{M}/{Y}"
        while True:
            try:
                nofitems = int(input("Enter the number of items you have purchased on this day: "))
                break
            except ValueError:
                print("Please enter a valid whole number for the item count.")

        for i in range(nofitems):
            item = input("Enter the name of the purchase: ")
            while True:
                try:
                    price = float(input(f"Enter the price of {item}: "))
                    break
                except ValueError:
                    print("Please enter a valid number for the price.")
            LOI.append(item)
            total = total + price
            
        log = (f"On {date}, you spent:", total, "on", LOI)
        json_write(log)
        days_bool = input("Do you want to add more days? [Y/N]: ")
        days_bool = days_bool.upper()

    with open("tracker_log.json", "r") as f:
        print(f.read())

    clear = input("Do you want to clear the document? [Y/N]: ")
    clear_log(clear)

# This function is used if the log gets too cluttered.
def clear_log(clear):
    while clear.upper() not in ("Y", "N"):
        clear = input("Please enter Y or N. Do you want to clear the document? [Y/N]: ")

    if clear.upper() == "Y":
        clear_check = input("Are you sure? [Y/N]: ")
        while clear_check.upper() not in ("Y", "N"):
            clear_check = input("Please enter Y or N. Do you want to clear the document? [Y/N]: ")
        
        if clear_check.upper() == "Y":
            with open("tracker_log.json", "w"):
                pass

        else:
            print("Restarting tracker...")
            U_DATA()

# To run and repeat the program.
while True:
    U_DATA()
    again = input("Do you want to run another session? [Y/N]: ").strip().upper() # Added .strip to account for any accidental spaces.
    while again not in ("Y", "N"):
        again = input("Please enter Y or N. Do you want to run another session? [Y/N]: ").strip().upper()
    if again != "Y":
        break