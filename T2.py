from talaba import TalabaCRUD

login=input("Login:")
parol=input("Parol:")

if login=="admin" and parol=="1234":

    print("Xush kelibsiz")

    talabaCrud=TalabaCRUD()

    while True:
        print("====== MENU ======")
        print("1. Talabalarni ko'rish")
        print("2. Talaba qo'shish")
        print("3. Talabani o'zgartirish")
        print("4.Talabani o'chirish")
        print("5. Chiqish")

        tanlov=input("Tanlang: ")

        if tanlov=="1":
            talabaCrud.Talaba_korish()
        elif tanlov=="2":
            talabaCrud.Talaba_qoshish()
        elif tanlov=="3":
            talabaCrud.Talaba_ozgartirish()
        elif tanlov=="4":
            talabaCrud.Talaba_ochirish()
        elif tanlov=="5":
            talabaCrud.yopish()
            print("Dastur tugadi.")
            break

        else:
            print("Noto'g'ri tanlov")

else:
    print("Login yoki parol noto'g'ri")