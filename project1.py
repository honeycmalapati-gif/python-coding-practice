name = input("Enter your name: ")
print(f"Hello welcome to the jungle: {name}")

should_we_play = input("Do you want to play? (Yes/No): ")
if should_we_play.lower() == "yes":
    print("Lets play")

    direction = input("do you want to go (left/right)? ").lower()
    if direction == "left":
        print("you went left so and fell off a cliff, u die!")
    elif direction == "right":
        choice = input("u went right, you see a bridge you wanna cross it or swim under it? (swim/cross)")
        if choice == "swim":
            print("you got eaten by an alligator, u die, the end!")
        else:
            print("you found gold, U WIN!")
    else:
        print("Not a valid input!, u die")

else:
    print("we are not playing!")