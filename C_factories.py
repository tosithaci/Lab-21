class Book:
    def __init__(self, isbn, title, author, price):
        if price < 0:
            raise ValueError("Cmimi nuk mund te jete negativ.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.price = price

    @classmethod
    def from_string(cls, data_str):
        try:
            parts = data_str.split(";")
            if len(parts) != 4:
                raise ValueError("Formati duhet te jete 'isbn;title;author;price'.")
            isbn, title, author, price_str = parts
            price = float(price_str)
            return cls(isbn, title, author, price)
        except Exception as e:
            raise ValueError(f"Gabim ne formatin e te dhenave: {e}")

    def __str__(self):
        return f"Libri: '{self.title}' nga {self.author} (ISBN: {self.isbn}) - Cmimi: {self.price:.2f} L"


class Member:
    def __init__(self, member_id, full_name, email):
        if member_id <= 0:
            raise ValueError("ID e anetarit duhet te jete me e madhe se 0.")
        if not full_name.strip():
            raise ValueError("Emri i plotë nuk mund të jete bosh.")
        if not Member.is_valid_email(email):
            raise ValueError("Email-i nuk eshte i vlefshem.")
        self.member_id = member_id
        self.full_name = full_name
        self.email = email

    @staticmethod
    def is_valid_email(email):
        return "@" in email and "." in email

    @classmethod
    def anonymous(cls):
        return cls(0, "Anonim", "anonim@shembull.com")

    def change_email(self, new_email):
        if not Member.is_valid_email(new_email):
            raise ValueError("Email-i i ri nuk eshte i vlefshem