usn = "admin"
pas = "12345" 
ulang = 0

if ulang == 0:
    usn1 = str(input("Masukkan username: "))
    pas1 = str(input("Masukkan password: "))
    if  (usn1 == usn and pas1 == pas):
        print("Login berhasil!")
    else:
        print("Login gagal, coba lagi")
        ulang += 1

if ulang == 1:
    usn1 = str(input("Masukkan username: "))
    pas1 = str(input("Masukkan password: "))
    if  (usn1 == usn and pas1 == pas):
        print("Login berhasil!")
    else:
        print("Login gagal, coba lagi")
        ulang += 1

if ulang == 2:
    usn1 = str(input("Masukkan username: "))
    pas1 = str(input("Masukkan password: "))
    if  (usn1 == usn and pas1 == pas):
        print("Login berhasil!")
    else:
        ulang += 1

if ulang == 3:
    print("Akun anda diblokir!")