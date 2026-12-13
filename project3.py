import json

def add_person():
    name =input("Enter your name: ")
    age = int(input("Enter your age: "))
    email = input("Enter your email: ")
    person={"name": name,
        "age": age, 
        "email": email}
    return person

def display_people(people):
    for i,person in enumerate(people):
        print(f"{i+1}. {person['name']}|{person['age']}|{person['email']}")

def delete_contact(people):
        display_people(people)
        while True:
            number=(input("Enter the number of the contact you want to delete: "))
            try:
                number=int(number)
                if number<=0 or number>len(people):
                    print("Invalid number,out of range.")
                else:
                    break
            except:
                print("Invalid number")

        people.pop(number-1)
        print("Contact deleted!")

def search_people(people):
    search_name=input("Enter the name you want to search: ").lower()
    results=[]
    for person in people:
        name=person['name']
        if search_name in name.lower():
            results.append(person)
    display_people(results)



print("Hi,Welcome to the contact management system!")
print()

with open("contacts.json","r") as f:
    people=json.load(f)["contacts"]

while True:
    print()
    print("Contact list size:",len(people))
    command=input("You can 'add','delete',search' and 'q' for quit:").lower()
    if command=="add":
        person=add_person()
        people.append(person)
        print("person added!")
    elif command=="delete":
        delete_contact(people)
    elif command=="search":
        search_people(people)
    elif command=="q":
        break
    else:
        print("Invalid command")

with open("contacts.json","w") as f:
    json.dump({"contacts":people},f)
