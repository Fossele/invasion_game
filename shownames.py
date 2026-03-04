import random
import pygame

def get_guest_list():
    guest_list = []

#to get the number of guest
    while True:
        guest_number = input("Enter a number of guest greater than 2: ")
        if guest_number.isdigit():
            guest_number = int(guest_number)
            if guest_number >= 3:
                 break
            
#to add guest
    for i in range(guest_number):
        name = input(f"Enter the name of guess #{i + 1}: ")
        guest_list.append(name)

    return guest_list



guest_list = get_guest_list()
        

        
       
def print_guest_list():
    print("Your invitation list")
    for name in guest_list:
     print(name)


print_guest_list()

def replace_guest(guest_list):
    list_size = len(guest_list)
    old_guess_id = random.randint(0, list_size-1)
    guest_list[old_guess_id] = input(f"\nThe guest {guest_list[old_guess_id]} can't be available. Please enter a new guest: ")

#replace_guest(guest_list)


guest_list.insert(0, "William")
guest_list.insert(len(guest_list)//2, "macalyster")

print_guest_list()
