a = int(input("Unesite cijeli broj: "))
if a == 0:
    print("broj ne smije biti 0")
else:
    pronađen = False
    for k in range(-abs(a), abs(a) + 1):
        if k == 0:
            continue
        if a % k == 0 and k % 2 == 0 and k % 3 == 0 and k % 7 == 0:
            print(k)
            pronađen = True
    if not pronađen:
        print("nema takvih djelitelja")