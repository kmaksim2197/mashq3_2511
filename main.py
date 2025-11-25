my_tuple = ("a", "b", "c", "d")
print("Birinchi qiymat:", my_tuple[0])
print("Ikkinchi qiymat:", my_tuple[1])

Natija = (0, "a"), (1, "b"), (2, "c"), (3, "d")
for indeks, qiymat in Natija:
    print(f"{indeks} — elementning indeksi (ya’ni tartib raqami),")
    print(f"{qiymat} — o’sha indeksi ostidagi asl element.\n")

mevalar = ("apple", "banana", "ok")
yangi_tuple = mevalar[:2] + ("ananas", "ko")  
print(yangi_tuple)

kalit_qiymat = {"a": "1", "b": "2"}  
almash = {v: k for k, v in kalit_qiymat.items()}
print(almash)

hayvonlar = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}
for hayvon, ovoz in hayvonlar.items():
    print(ovoz)
print("Bunday hayvon bazada yo'q")

sonlar = list(range(1, 101))
tanlanganlar = [x for x in sonlar if x % 3 == 0 and x % 5 == 0]
print(tanlanganlar)

matnlar = ["salom", "assalom", "aa", "boo", "mmm"]
natija = [s for s in matnlar if s.count('a') >= 2]
print(natija)
