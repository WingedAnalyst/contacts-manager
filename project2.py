                                                                  # Importing json to save the contacts to read and write them.
# ***********************************************************************************************************************************************

import json


                                                                    # Function to add a person into the directory
# ***********************************************************************************************************************************************
def addPerson (People):
    name = input("Name: ")
    age = input("Age: ")
    email = input("email: ")
    person = {"Name" : name, "Age" : age, "Email" : email}
    return person 
                                                                        # Function to delete a person into the directory
# ***********************************************************************************************************************************************

def delPerson(People):
    displayPeople(People)

    while True:     
        number = input ("Enter a number to delete the corresponding person: ")
        try:
            number = int(number)
            if number <= 0 or number > len(People):
                print ("Invalid Selection, OUT OF RANGE")
            else: 
                break
        except:
            print ("Invalid selection, Try Again")    

    People.pop(number - 1)

                                                       # Function to disply a funtion (I saw myself having to write this code twice, so made a function)
# **************************************************************************************************************************************************************************

def displayPeople(People):
    for i, person in enumerate(People):
        print (i + 1 , "-" , person["Name"], "|" , person["Age"], "|" , person["Email"]) 



                                                                     # Function to seach a person
# **************************************************************************************************************************************************************************


def searchPerson(People):
    searchName = input ("search for a name: ").lower()
    results = []

    for person in People:
            name = person["Name"]
            if searchName in name.lower(): 
                results.append(person)
                displayPeople(results)
                quit()
            else:
                print ("Not Found, Try again")



                                                                            # The main course :P
# **************************************************************************************************************************************************************************
        
print ()
print ("Welcome to my Directry!!!!!!")
print ()

with open("contacts.json", "r") as f:
    People = json.load(f)["Contacts"]

#People = [] Not needed if using json fie to save. 

while True:
    print ("Contact List size - ", len(People))
    command = input ("Hola! You can now Add, Del and search a person!" \
    "Q to quit : ").lower()

    if command == "add":
        person = addPerson(People)
        People.append(person)
        print ("Person Added!")

    elif command == "del":
      delPerson(People)
      print ("Person Dleted!!!")

    elif command == "search":
        searchPerson(People)

    elif command == "q":
        break
    else: print ("invalid Command, Try again!")

                                                            # Overwrite to Save contacts to file after every operation
#**********************************************************************************************************************************************************************
    with open("contacts.json", "w") as f:
        json.dump({"Contacts" : People}, f)