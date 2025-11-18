def main():
    
    try:
        #initialise books list
        booksList = []
        infile = open("theBooksList.txt", "r")
        line = infile.readline()
        while line:
            booksList.append(line.rstrip("\n").split(",")
            )
            line = infile.readline()
        infile.close()

    except FileNotFoundError :
        print("the <booksList.txt> file is not found")
        print("Starting a new books list!")
        booksList = []

    choice = 0
    while choice !=4:
        print ("***Books Manager***")
        print ("1) Add a Book")
        print ("2) Lookup a Book")
        print ("3) Display a Books")
        print ("4) Quit")
        choice = int(input())

        if choice == 1:
            print("Adding a Book...")
            nBook = input("Enter the name of the book>>> ")
            nAuthor = input("Enter the author of the book>>> ")
            nPages = input("Enter the number of pages>>> ")
            booksList.append([nBook, nAuthor, nPages])

        elif choice == 2:
            print("Looking up for a book...")
            keyword = input("Enter Search Term: ")
            for book in booksList:
                if keyword in book:
                    print(book)
            
        elif choice == 3:
            print("Displaying all books...")
            for i in range(len(booksList)):
                print(booksList[i])

        elif choice == 4:
            print("Quitting Program")
    print("Program Terminated!")

    #saving to external txt file
    outfile = open("theBooksList.txt", "w")
    for book in booksList:
        outfile.write(",".join(book) + "\n")
    outfile.close()



if __name__ == "__main__":
    main()