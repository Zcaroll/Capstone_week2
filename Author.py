
class Author:
    def __init__(self, name):
        # Initialize author with name and empty book list
        self.name = name
        self.books_published = []

    def Publish(self, title):
        # Check if the book is already published
        if title in self.books_published:
            print(f"The book '{title}' has already been published by {self.name}.")
        else:
            self.books_published.append(title)

    def __str__(self):
        # return string of author and their books
        return f"Author: {self.name}, Books Published: {', '.join(self.books_published)}"
    


def main():
    # Authors
    # Authors and books chosen by copilot
    a = Author("Jane Austen")
    b = Author("Mark Twain")

    a.Publish("Pride and Prejudice")
    b.Publish("The Adventures of Tom Sawyer")

    print(a.name)
    print(b.name)
    print(a)
    print(b)

main() # Call the main function