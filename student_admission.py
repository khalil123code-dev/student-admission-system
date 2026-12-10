def get_num(prompt, min_v, max_v):
    while True:
        try:
            num = float(input(prompt))
            if min_v <= num <= max_v:
                return num
            else:
                print(f'Please enter a number between {min_v} and {max_v}')
        except ValueError:
            print('Invalid input!Please enter a number.')
while True:
    name = input("Enter your full name: ").strip()
    if name and name.replace(" ", "").isalpha():
        break
    print("Invalid input! Please enter a valid name using letters only.")
programs = {'1': ('Bachelor', 18) , '2': ('Master', 22) , '3': ('PhD', 24) ,}
print('1: Bachelor | 2: Master | 3: PhD')
while True:
    choice = input('Choose your program (1, 2, or 3): ')
    if choice in programs:
        break
    print('Invalid choice! Please enter 1, 2, or 3. ')
program_name, min_age = programs[choice]
age = get_num('Enter your age: ', 7, 70)
if age < min_age:
    print(f'Sorry! Minimum age for {program_name} is {min_age}.')
    exit()
if choice == '1':
    subjects = ['English', 'Mathematics', 'Programming']
    total = 0
    for sub in subjects:
        total += get_num(f'Enter {sub} grade: ', 0, 100)
    min_percent = 60
    percent = total / len(subjects)
    summary = (f'Total: {total} | Percent: {percent:.1f}%')
    if percent >= min_percent:
        status = 'Accepted'
        print('Congratulations! You have been accepted.')
    else:
        status = 'Rejected'
        print(f'Sorry! Minimum percent is {min_percent}%.')
elif choice == '2':
    min_gpa = 2.5
    gpa = get_num('Enter your Bachelor GPA (0-4): ', 0, 4)
    summary = (f'Bachelor GPA: {gpa}')
    if gpa >= min_gpa:
        status = 'Accepted'
        print('Congratulations! You are accepted in the Master program.')
    else:
        status = 'Rejected'
        print(f'Sorry! Minimum GPA for Master is {min_gpa}.')
elif choice == '3':
    min_gpa = 3.0
    min_certs = 2
    gpa = get_num('Enter your Master GPA (0-4): ', 0, 4)
    certs = get_num('How many certificates do you have? ', 0, 20)
    summary = (f'Master GPA: {gpa} | Certificates: {int(certs)}')
    if gpa >= min_gpa and certs >= min_certs:
        status = 'Accepted'
        print(f'Congratulations! You have been accepted in the PhD program.')
    else:
        status = 'Rejected'
        print(f'Sorry! Minimum GPA is {min_gpa} and minimum certificates is {min_certs}.')
print('========== STUDENT REPORT ==========')
print(f'Student name: {name}')
print(f'Age: {int(age)}')
print(f'Program: {program_name}')
print(f'Status: {status}')
print(f'Summary: {summary}')
print('====================================')