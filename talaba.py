import sqlite3

class TalabaCRUD:
    def __init__(self):
        self.conn=sqlite3.connect("talaba.db")
        self.cursor=self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS talaba(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ism TEXT NOT NULL,
            yosh INTEGER,
            ball INTEGER
        )
        """)

        self.conn.commit()

    def Talaba_qoshish(self):
        ism=input("Ism: ")
        yosh=int(input("Yosh: "))
        ball=int(input("Ball: "))

        self.cursor.execute("INSERT INTO talaba(ism, yosh, ball) VALUES(?,?,?)",(ism, yosh, ball) )

        self.conn.commit()
        print("Talaba qo'shildi")

    def Talaba_korish(self):
        talabalar=self.cursor.execute("SELECT * FROM talaba").fetchall()

        if len(talabalar)==0:
            print("Talabalar yo'q")
            return

        for talaba in talabalar:
            print("----------------------")
            print("ID   :",talaba[0])
            print("Ism  :",talaba[1])
            print("Yosh :",talaba[2])
            print("Ball :",talaba[3])

    def Talaba_ozgartirish(self):
        id=int(input("ID: "))
        ism=input("Yangi ism: ")
        yosh=int(input("Yangi yosh: "))
        ball=int(input("Yangi ball: "))

        self.cursor.execute("UPDATE talaba SET ism=?, yosh=?, ball=? WHERE id=?",(ism, yosh, ball, id) )

        self.conn.commit()
        print("Talaba yangilandi")

    def Talaba_ochirish(self):
        id=int(input("ID: "))

        self.cursor.execute("DELETE FROM talaba WHERE id=?",(id,))

        self.conn.commit()
        print("Talaba o'chirildi")

    def yopish(self):
        self.conn.close()