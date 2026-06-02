count = 0

spl = {'!','@','#','$','%','^','&','*','(',')','_'}

while count < 3:
    pswd = input("Enter your password: ")

    is_captial = False
    is_small = False
    contains_spl = False
    contains_digit = False

    if len(pswd) < 8:
        print("Password is less than 8 characters")
        count += 1
        continue

    for i in pswd:
        if i.isupper():
            is_captial = True
        elif i.islower():
            is_small = True
        elif i in spl:
            contains_spl = True
        elif i.isdigit():
            contains_digit = True

    if is_captial and is_small and contains_digit and contains_spl:
        print("success")
        break
    else:
        print("Password must contain uppercase, lowercase, digit, and special character")
        count += 1


       