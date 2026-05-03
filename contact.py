import sys
import csv
import phonenumbers
from phonenumbers.phonenumberutil import (region_code_for_country_code, region_code_for_number,NumberParseException)
from tabulate import tabulate
import os
from pyfiglet import Figlet


def menu():
    figlet = Figlet()
    print(figlet.renderText("Contact book"))
    table = [[1, "Create a new contact"], [2, "Search for a contact"], [3, "View contact book"],
             [4, "Delete a contact"]]
    header = ["number", "option"]
    print(tabulate(table, header, tablefmt="grid"))


def main():
    menu()
    x = int(input("Type the number: "))
    option(x)
    

def option(x):
    try:
        if x == 1:
            create_contact()
            final()    
        elif x == 2:
            print(find_contact(input("Enter the Number or Name: "),file_name="contact_card.csv"))
            final()   
        elif x == 3:
            show_contact_list()
            final()   
        elif x == 4:
            print(delete_contacts(input("Enter the Name or Contact Number you wish to delete: ")))
            final()  
        else:
            print("Enter a valid number")
            final()
    except ValueError:
        print("Invalid input")
        final()

def final():
    y=input("Want to quit (y/n): ")
    if y=="y":
        sys.exit("Thankyou for using our service")
    elif y=="n":
        main()


def is_valid(n):
    try:
        pn = phonenumbers.parse(n)  
        if phonenumbers.is_valid_number(pn) == True:
            return True
        else:
            return False
    except NumberParseException :
        return False
       
        

def get_code(n):
    pn = phonenumbers.parse(n)
    return (region_code_for_country_code(pn.country_code))

def save_contact(name, num, file_name):
    if os.path.isfile(file_name):
        with open(file_name, "a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Name", "Number", "Country"])
            writer.writerow({"Name": name, "Number": num, "Country": get_code(num)})
            print("Contact succesfully created")
    else:
        with open(file_name, "w",newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Name", "Number", "Country"])
            writer.writeheader()
            writer.writerow({"Name": name, "Number": num, "Country": get_code(num)})
            print("Contact succesfully created")
    

def create_contact():
    num = input("Enter the contact number along with the country code: ")
    if num and not num.isalpha():
        if is_valid(num)==True:
            name = input("Name of the contact: ")
            save_contact(name,num,"contact_card.csv")
        else:
             print("Invalid number")
    else:
        print("Invalid input")
        
        

def find_contact(s,file_name):
    with open(file_name) as file:
        reader = csv.reader(file)
        for row in reader:
            for i in row:
                if i == s:
                    return (tabulate([["Name", row[0]], ["Contact Number", row[1]], ["Country", row[2]]], tablefmt="grid"))
                    sys.exit()

        sys.exit("Invalid name or number")


def show_contact_list():
    with open("contact_card.csv") as file:
        table = csv.reader(file)
        print(tabulate(table, headers="firstrow", tablefmt="grid"))


def delete_contacts(name, file_name="contact_card.csv"):
    try:
        rows = []
        contact_found = False
        with open(file_name, mode='r') as file:
            reader = csv.reader(file)
            header = next(reader)  #
            for row in reader:
                if row[0].lower() == name.lower():
                    contact_found = True
                else:
                    rows.append(row)
        
        if contact_found:
            with open(file_name, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(header)  
                writer.writerows(rows)  
            return f"Contact '{name}' deleted successfully."
        else:
            return f"Contact '{name}' not found."
    
    except FileNotFoundError:
        return "File not found."


if __name__=="__main__":
    main()