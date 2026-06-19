def quotes_saver():
    while True:
        print("(1) Save a quote")
        print("(2) View all quotes")
        print("(3) Quit")
        menu = int(input("Select a number: "))
        filename = "quotes-saver.txt"
        if menu == 1:
            quote = input("Write a quote: ")
            with open(filename, "a") as file:
                file.write(f"{quote}\n")
        elif menu == 2:
            try:
                with open(filename, "r") as file:
                    content = file.readlines()
                    count = 1
                    for texts in content:
                        print(f"{count}) {texts}")
                        count += 1
            except FileNotFoundError:
                print("No quotes saved yet.")
        elif menu == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid input")


quotes_saver()
