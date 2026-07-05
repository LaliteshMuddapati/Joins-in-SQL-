import sqlite3

import pandas as pd


conn=sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE author (author_id INTEGER PRIMARY KEY,  author_name TEXT NOT NULL UNIQUE);""")

conn.execute("""CREATE TABLE book (book_id INTEGER PRIMARY KEY, book_title TEXT NOT NULL, author_id INTEGER);""")

conn.executemany("INSERT INTO author VALUES (?, ?)", [(1, 'Roald Dahl'), (2, 'J.K. Rowling'), (3, 'Rick Riordan'), (4, 'Jeff Kinney'), (5, 'Dav Pilkey'), (6, 'LemonY Snicket')])

conn.executemany("INSERT INTO book VALUES (?, ?, ?)", [(1, 'Charl;ie and the chocolate factory', 1), (2, 'James and the giant peach', 1), (3, 'Harry Potter and the Philosophers stone', 2), (4, 'Harry Potter and the chamnber of secrets', 2), (5, 'The Lighning theif', 3), (6, 'The sea of monsters', 3), (7, 'Diary of a wimpy kid', 4) ])

conn.commit()


authors=pd.read_sql("SELECT * FROM author;", conn)
books=pd.read_sql("SELECT * FROM book;", conn)
print("Author table")
print(authors)
print()
print("Books table")
print(books)
print()


inner=pd.read_sql("SELECT author.author_name, book.book_title FROM author INNER JOIN book ON author.author_id = book.author_id;", conn)
print("INNER JOIN - authors matched with thir books")
print(inner)
print()


left=pd.read_sql("SELECT author.author_name, book.book_title FROM author LEFT JOIN book ON author.author_id = book.author_id;", conn)
print("LEFT JOIN - all authors, NULL where no book is found")
print(left)
print()


cross=pd.read_sql("SELECT author.author_name, book.book_title FROM author CROSS JOIN book WHERE author.author_id <=2;", conn)
print("CROSS JOIN - first 2 authors paired with every book")
print(cross)
print()


union=pd.read_sql("SELECT author_name AS name, Author AS type FROM author UNION SELECT book_title AS name, book AS type FROM book;", conn)
print("UNION - all author name and book titles combined")
print(union)



conn.close()