password = str(input("Please enter a password to check its strength : "))
password_strength = 0
length_checker_1 = False
length_checker_2 = False
upper_checker_1 = False
upper_checker_2 = False
upper_checker_3 = False
number_checker_1 = False
number_checker_2 = False
number_checker_3 = False
symbol_checker_1 = False
symbol_checker_2 = False
symbol_checker_3 = False
total_strength = ""
list_of_symbols = ("@, #, $, %, !, ^, &, *, (, ), -, _, +, =, {, }, \, |, :, ;, ', ,, ., /, ?, <, >, `, ~ ")
second_list = ('"')
total_upper = 0
total_number = 0
total_symbols = 0
while True:
    if len(password) >= 10:
        password_strength += 3
        length_checker_1 = True
    if len(password) >= 20:
        password_strength += 5
        length_checker_2 = True

    
    for char in password:
        if char.isupper():
            total_upper += 1

    if total_upper >= 1:
        password_strength += 1
        upper_checker_1 = True

    if total_upper >= 2:
        password_strength += 1
        upper_checker_2 = True

    if total_upper >= 3:
        password_strength += 1
        upper_checker_3 = True

    
    for char in password:
        if char.isdigit():
            total_number +=1

    if total_number >= 1:
        password_strength += 1
        number_checker_1 = True

    if total_number >= 2:
        password_strength += 1
        number_checker_2 = True

    if total_number >= 3:
        password_strength += 1
        number_checker_3 = True

    for char in password:
        if char in list_of_symbols or char in second_list:
            total_symbols += 1
    if total_symbols >= 1:
        password_strength += 1
        symbol_checker_1 = True

    if total_symbols >= 2:
        password_strength += 1
        symbol_checker_2 = True

    if total_symbols >= 3:
        password_strength += 1
        symbol_checker_3 = True

    if password_strength < 7:
        total_strength = "weak"

    if password_strength >= 7:
        total_strength = "medium"

    if password_strength > 13:
        total_strength = "strong"

    print(f"Your password strength is {total_strength}")
    if total_strength == "strong":
        break
    if not total_strength == "strong":
        yes_no = str(input("Would you like to see the recommended changes. Yes or No : ")).lower()
        if yes_no == "yes":
            print("Some recommeded changes are")
            if length_checker_2 == False:
                print("Increase the length of the password.")
            if upper_checker_2 == False:
                print("Make some of the characters in the password uppercase.")
            if upper_checker_2 == True and upper_checker_3 == False:
                print("Make some of the characters in the password uppercase.")
            if number_checker_2 == False:
                print("Add some numbers to the password.")
            if number_checker_2 == True and number_checker_3 == False:
                print("Add some numbers to the password.")
            if symbol_checker_2 == False:
                print("Add symbols to the password.")
            if symbol_checker_2 == True and symbol_checker_3 == False:
                print("Add symbols to the password.")
        else:
            print("No recommendations will be shown")
        
        changes = str(input("Would you like to make any changes? Yes or No : ")).lower()
        if changes == "yes":
            password = str(input("Please enter the new password. : "))
            password_strength = 0
            total_symbols = 0
            total_number = 0
            total_upper = 0
        else:
            print("No changes are being made. Have a great day.")
            break