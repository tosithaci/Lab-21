class Book:
    def __init__(self, isbn, title, author, price):
        if price < 0:
            raise ValueError("Cmimi nuk mund te jete negativ.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.price = price

    def __str__(self):
        return f"Libri: '{self.title}' nga {self.author} (ISBN: {self.isbn}) - Cmimi: {self.price} Lekë"


class Member:
    def __init__(self, member_id, full_name, email):
        if member_id <= 0:
            raise ValueError("ID e anetarit duhet te jete me e madhe se 0.")
        if not full_name.strip():
            raise ValueError("Emri i plote nuk mund të jete bosh.")
        if "@" not in email or "." not in email:
            raise ValueError("Email-i duhet të përmbajë '@' dhe '.'.")

        self.member_id = member_id
        self.full_name = full_name
        self.email = email

    def __str__(self):
        return f"Anetari: {self.full_name} (ID: {self.member_id}, Email: {self.email})"


if __name__ == "__main__":
    try:
        b = Book("97899943", "Python Baze", "A. Hoxha", 1200.0)
        print(b)

        m = Member(12, "Arta Kola", "arta.kola@example.com")
        print(m)
    except ValueError as e:
        print("Gabim:", e)
