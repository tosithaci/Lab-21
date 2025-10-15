class Book:
    def __init__(self, isbn, title, author, price):
        if price < 0:
            raise ValueError("Cmimi nuk mund te jete negativ.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.price = price

    def apply_discount(self, percent):
        if not (0 <= percent <= 50):
            raise ValueError("Zbritja duhet te jete midis 0% dhe 50%.")
        discounted_price = self.price * (1 - percent / 100)
        return discounted_price

    def _format_money(self, value):
        return f"{value:.2f} L"

    def __str__(self):
        return f"Libri: '{self.title}' nga {self.author} (ISBN: {self.isbn}) - Cmimi: {self._format_money(self.price)}"


class Member:
    def __init__(self, member_id, full_name, email):
        if member_id <= 0:
            raise ValueError("ID e anetarit duhet te jete me e madhe se 0.")
        if not full_name.strip():
            raise ValueError("Emri i plote nuk mund te jete bosh.")
        if "@" not in email or "." not in email:
            raise ValueError("Email-i duhet te permbaje '@' dhe '.'.")

        self.member_id = member_id
        self.full_name = full_name
        self.email = email

    def change_email(self, new_email):
        if "@" not in new_email or "." not in new_email:
            raise ValueError("Email-i i ri nuk eshte i vlefshem.")
        self.email = new_email

    def __str__(self):
        return f"Anetari: {self.full_name} (ID: {self.member_id}, Email: {self.email})"
