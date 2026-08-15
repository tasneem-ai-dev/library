#setup
library=[]
wish_book=[]
#library management
book=input("Enter the name of a book you own: ").capitalize()
if book :
    library.append(book)
else:
    print("No book entered.")
book=input("Enter the name of another book you own or (Press Enter to skip): ").capitalize()
if book :
    library.append(book)
print(f"Your library: {library}")
#wishlist management    
book=input(f"Enter the name of a book you wish to have in the future: ").capitalize()
if book :
    wish_book.append(book)
else:
    print("No book entered.")
book=input("Enter the name of another book you wish to have in the future or (Press Enter to skip): ").capitalize()   
if book:
    wish_book.append(book)
print(f"Your wishlist: {wish_book}")
book=input(f"Enter the name of a book from your wishlist that you have acquired or (Press <Enter> to skip): ").capitalize()
if book in wish_book :
    wish_book.remove(book)
    library.append(book)
    print(f"\nUpdated librart: {library}\nUpdated wishlist: {wish_book}")
else:
    print(f"\n{book} is not in your wish list.")  
#Donation    
book=input("Enter the name of a book from your library you wish to donate or (Press <Enter> to skip): ").capitalize()
if book in library :
    library.remove(book)
    print(f"Final library after Donation: {library} ")      
