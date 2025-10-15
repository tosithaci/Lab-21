from A_models import Book, Member
from B_methods import Book as BookMethods, Member as MemberMethods
from C_factories import Book as BookFactory, Member as MemberFactory

def format_report(book):
    base_price = book.price
    discounted_price = book.apply_discount(20)
    return f'- Book[{book.isbn}] "{book.title}" — {book.author} | Bazë: {book._format_money(base_price)} | -20%: {book._format_money(discounted_price)}'

def main():
  
    b1 = BookFactory("97899943", "Python Baze", "A. Hoxha", 1200.0)
    b2 = BookFactory("97822222", "Struktura te Dhenash", "E. Leka", 800.0)

    b3 = BookFactory.from_string("97811111;Algoritme;B. Dervishi;900")
    b4 = BookFactory.from_string("97833333;Programim;M. Dashi;1500")

    books = [b1, b2, b3, b4]

    m1 = MemberFactory(12, "Arta Kola", "a.kola@shkolla.al")
    m2 = MemberFactory(15, "Bledi Hysa", "b.hysa@uni.edu")
    m3 = MemberFactory.anonymous()

    members = [m1, m2, m3]

    print("LIBRAT:")
    for book in books:
        print(format_report(book))

    print("\nANETARET:")
    for member in members:
        print(f'- Member[{member.member_id}] {member.full_name} <{member.email}>')

    expensive_books = [book for book in books if book.price > 1000]
    print(f"\nNumri i librave me cmim mbi 1000 L: {len(expensive_books)}")

if __name__ == "__main__":
    main()
