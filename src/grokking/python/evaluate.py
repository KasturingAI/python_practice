import sqlite3

from aiosqlite import cursor

db_connection = sqlite3.connect('inventory_db')

def create_table():
    cursor = db_connection.cursor()
    cursor.execute(
        """
        CREATE TABLE EMPLOYEE(
                                 id INTEGER PRIMARY KEY,
                                 name TEXT,
                                 department TEXT,
                                 salary REAL
        );
        """
    )
    print(f'Table creation successful')
    db_connection.commit()
    db_connection.close()

def insert_records(records):
    cursor = db_connection.cursor()
    cursor.executemany(
        """
        insert into EMPLOYEE (id,name,department,salary) values (?,?,?,?)
        """,
        records
    )
    records = cursor.rowcount
    print(f'{records} inserted Successfully in Employee table')
    db_connection.commit()
    db_connection.close()

def get_records(criteria):
    cursor = db_connection.cursor()
    cursor.execute(
        """
        select id,name,department,salary from EMPLOYEE where id = ?
        """,
        (criteria,)
    )
    res = cursor.fetchall()[0]
    return res
def update(update_value,criteria):
    cursor = db_connection.cursor()
    cursor.execute(
        """
        update EMPLOYEE set salary = ? where id = ? 
        """,
        (update_value,criteria)
    )
    db_connection.commit()
    return cursor.rowcount
#insert_records([(1,'Rohit Raj','Engineering',10000000.00),(2,'Pooja','Engineering',10000000.00)])
#create_table()
#print(get_records(1))
print(f'{update(200000000.00,1)} rows updated succcessfully')
print(get_records(1))

