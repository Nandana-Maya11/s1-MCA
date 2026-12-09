class Publisher:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Publisher:",self.name)
class Book(Publisher):
    def __init__(self,name,title,author):
        Publisher.__init__(self,name)
        self.title=title
        self.author=author
    def display(self):
        print("Publisher:",self.name)
        print("Title:",self.title)
        print("Author:",self.author)
class Python(Book):
    def __init__(self,name,title,author,price,page):
        Book.__init__(self,name,title,author)
        self.price=price
        self.page=page
    def display(self):
        Book.display(self)
        print("Price:",self.price)
        print("Numberof pages:",self.page)
name=input("Enter publisher name:")
title=input("Enter book title:")
author=input("Enter author name:")
price=input("Enter price:")
page=input("Enter number of pages:")
p=Python(name,title,author,price,page)
print("\nBOOK DETAILS")
p.display()
