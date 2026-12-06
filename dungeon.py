print("=== The Dark Cave ===")
name = input("What is your name? ")
print("Hello, " + name + "! You are standing in front of a dark cave.")

choice = input("Do you go 'in' or 'run'? ")

if choice == "in":
    print("You walk into the cave. It is dark and cold.")
elif choice == "run":
    print("You run home. The end!")
else:
    print("You stand there confused. The end!")
