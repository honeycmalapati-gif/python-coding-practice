       
def add_person():
    name = input("Name: ")
    age = input("Age: ")
    email = input("Email: ")

    person = {"name" : name , "age": age, "email": email}
    return person

def delete_contact(people):
    for i, person in enumerate(people):
        print(i+1, "-", person["name"],"|",person["age"],"|", person["email"])
    while True:
        number = input("enter a number to delete: ")
        try:
            number = int(number)
        except:
            print("invalid input")
        
        people.pop(number -1)

def search(people):
    search_name = input("search for a name: ")
    results = []

    for person in people: 
        name = person["name"]
        if search_name in name.lower():
            results.append(person)

    display_people(results)


print("Hi, welcome to the contact management system: ")
print()

people = []
while True:
    command = input("Enter (ADD/Delete/search/q): ").lower()


    if command == "add":
        person = add_person()
        people.append(person)
        print("Person added")
    elif command == "delete":
        delete_contact(people)
    elif command == "search":
        pass
    elif command == "q":
        break
    else:
        print("invalid input")



