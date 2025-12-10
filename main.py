natija = ["juft" if x % 2 == 0 else "toq" for x in range(1, 11)]
print(natija)



from math import sqrt

kvadratlar = [4, 9, 16, 25]
ildizlar = [sqrt(x) for x in kvadratlar]
print(ildizlar)



beshga_bolinadigan = [x for x in range(0, 51, 5)]
print(beshga_bolinadigan)



sozlar = ["hello", "world", "python"]
katta = [soz.upper() for soz in sozlar]
print(katta)




transport = ["car", "bike", "bus"]
teskari = [soz[::-1] for soz in transport]
print(teskari)





raqamlar = [1, 2, 3, 4]
ikki_barobar = [x * 2 for x in raqamlar]
print(ikki_barobar)
