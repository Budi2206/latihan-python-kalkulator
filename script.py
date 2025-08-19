while True :
    print("\n=====Pilih Kalkulator=====")
    print("1. Aritmatika")
    print("2. Pangkat")
    print("3. Akar")
    print("4. Keluar")
    state = input("Masukkan Angakanya Saja = ")

    if (state == "1") :
        print("=====Kalkulator Aritmatika=====")
        print("Masukkan Angka Pertama : ")
        a = input()

        print("Masukkan Angka kedua : ")
        b = input()

        print("Masukkan Operator bilangan")
        opr = input()
        if (opr == "+") :
            value = int(a) + int(b)
        elif (opr == "-") :
            value = int(a) - int(b)
        elif (opr == ":") :
            value = int(a) / int(b)
        elif (opr == "*") :
            value = int(a) * int(b)
        else :
            print("Operator yang anda masukkan salah harap masukkan dengan benar")
        print(f"Hasil Dari {a} {opr} {b} = {value}")
    elif (state == "2") :
        print("Kalkulator\n")
        print("Masukkan Angka Pertama : ")
        a = input()

        print("Masukkan Angka kedua : ")
        b = input()
        value = pow(int(a), int(b))

        print(f"Hasil Dari Pangkat {a} Dengan {b} adalah = {value}")
    elif (state == "3") :
        print("Kalkulator\n")
        print("Masukkan Angka Yang Ingin Diakar : ")
        a = input()

        value = int(a) ** 0.5
        value2 = int(a) ** (1/3)
        print(f"Hasil Dari Akar Kuadrat Angka {a} Adalah = {value} Dan Akar Kubiknya Yaitu {value2}")
    elif (state == "4") :
        break
    else :
        print("Angka Yang Anda Masukkan Salah")


