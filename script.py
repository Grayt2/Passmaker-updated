import random, math

alphabet = ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z")
password = ""
r = random.randint(20, 35)

def passmaker(save = bool):
    """
    Passmaker is a function that can make a password with the lowest index value of 20 supporting random letters and numbers and one special charactor.

    The save paramator is a booling variable to see if you want to save the password to a file named "Password.txt" (file location can be changed).

    Requirements: random, math and if you want to save it to a file datetime.
    """
    global password, alphabet, r

    for i in range(r):  #loop runs a large number of math formulas I made up randomly to make a long string of numbers and periods
        if i % 10 == 0 and i != 0:
            password = password + str(round((i + 2) ** 1.66))
        else:
            password = password + str(round(math.sqrt((i // r) + 1)))  #use of the math import
        if i > 30:
            random.randint(10, 20)
        if password == int:
            password = int(password) >> random.randint(1, 5)

    for x in password:
        z = random.randrange(0, len(alphabet) - 1)
        r2 = random.randint(1, 2)
        try:  #runs this when ones still exist in the code and won't give any errors
            dex = password.index("1")
            if r2 == 1:
                password = password.replace(password[dex], alphabet[z].lower(), 1)
            if r2 == 2:
                password = password.replace(password[dex], alphabet[z].upper(), 1)
        except ValueError:  #breaks the loop when no more ones are found
            break
    password = password.replace(password[random.randint(0, len(password) - 1)], "$", 1)

    if save:  #checks to see if you want to save the password to a file
        try:  #try to see if the file already exists and if not runs code below otherwise see following comment
            import datetime
            file = open("password.txt", "x")
            file.write(f"({(datetime.datetime.now()).strftime("%c")} {password})\n")
        except:  #This uses the error it would make to run code to just write to the file
            import datetime
            file = open("password.txt", "a")
            file.write(f"({(datetime.datetime.now()).strftime("%c")}, {password})\n")
    return f"password is: {password} and is {len(password)} Long."


print(passmaker(save=False))  #Calls the passmaker function and prints it out with file saving as true
