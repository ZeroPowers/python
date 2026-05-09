import csv
import pickle

def valid_s(val, max_l):
    return isinstance(val, str) and 0 < len(val) <= max_l

def valid_i(val):
    return isinstance(val, int) and val > 0

def valid_b(val):
    return isinstance(val, bool)

#1
employees_list = []

while True:
    first_name = input("Please introduce the first name(max 25 characters): ")
    while not valid_s(first_name, 25):
        print("Invalid. The first name introduced must be not empty and have a maximum of 25 characters.")
        first_name = input("Please introduce the first name(max 25 characters): ")

    last_name = input("Please introduce the last name(max 25 characters): ")
    while not valid_s(last_name, 25):
        print("Invalid. The last name introduced must be not empty and have a maximum of 25 characters.")
        last_name = input("Please introduce the last name(max 25 characters): ")

    yearsi = input("Please introduce the number of years of employment (strictly positive integer): ")
    while not yearsi.isdigit() or not valid_i(int(yearsi)):
        print("Invalid. The number of years of employment must be positive.")
        yearsi = input("Please introduce the number of years of employment (strictly positive integer): ")

    tf = input("Is the employee still working here? (True/False): ")
    while tf.lower() not in ['true', 'false']:
        print("Invalid. The answear can be only True or False.")
        tf = input("Is the employee still working here? (True/False): ")

    employees_list.append({
        'first_name': first_name,
        'last_name': last_name,
        'years_worked': int(yearsi),
        'still_working': tf.lower() == 'true'
    })

    continue_in = input("Add another employee? (y/n): ")
    if continue_in.lower() != 'y':
        break

#2
with open('employee_data.csv', mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=employees_list[0].keys())
    writer.writeheader()
    writer.writerows(employees_list)

with open('export.dat', mode='wb') as file:
    pickle.dump(employees_list, file)

with open('export.dat', mode='rb') as file:
    exported_data = pickle.load(file)

with open('export.csv', mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=exported_data[0].keys())
    writer.writeheader()
    writer.writerows(exported_data)
