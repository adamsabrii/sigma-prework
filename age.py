from datetime import datetime

while True:
    birthday = input("Please enter your birthday 'dd-mm-yyyy': ").strip()
    if birthday[2] == '-' and birthday[5] == '-' and len(birthday) == 10:
        break
    print("Please follow the format")
birthdate = datetime.strptime(birthday, '%d-%m-%Y')
current_date = datetime.now()
diff = current_date - birthdate
age = diff.days / 365
print(f"You are {int(age)} years old!")
