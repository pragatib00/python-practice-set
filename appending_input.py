#program to append the user input to the file until user types 'exits'

def appending_input():
    with open("input.txt", "a") as file:
        while True:
            user_input = input("Enter anything (type 'exit' or 'exits' to stop): ").lower()
            
            if user_input in ("exit", "exits"):
                print("Exiting... All inputs saved.")
                break
            else:
                file.write(user_input + "\n")

print(appending_input())
