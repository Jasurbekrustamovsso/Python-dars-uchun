"""
╔══════════════════════════════════════════════════════════════════════╗
║           PYTHON ASOSLARI - BOSHLANG'ICHLAR UCHUN                  ║
║           Big Python Learning Program v1.0                          ║
║                                                                      ║
║   Mavzular: if/elif/else, for, while, lambda,                       ║
║             data structures (list, dict, tuple, set), functions      ║
╚══════════════════════════════════════════════════════════════════════╝

Ushbu dastur Python dasturlash tilining asosiy tushunchalarini
amaliy misollar orqali o'rgatadi. Har bir bo'lim:
  1. Nazariy tushuntirish (izoh sifatida)
  2. Tayyor kodlar (ishlaydi)
  3. Mashqlar (o'zingiz yozing)

Dasturni ishga tushiring: python main.py
"""

import random
import time

# ═══════════════════════════════════════════════════════════════
# YORDAMCHI FUNKSIYALAR (dasturni chiroyli ko'rsatish uchun)
# ═══════════════════════════════════════════════════════════════

def chiziq(belgi="═", uzunlik=60):
    """Ajratuvchi chiziq chiqaradi"""
    print(belgi * uzunlik)

def sarlavha(matn):
    """Bo'lim sarlavhasini chiqaradi"""
    print()
    chiziq()
    print(f"  {matn}")
    chiziq()
    print()

def kichik_sarlavha(matn):
    """Kichik sarlavha chiqaradi"""
    print(f"\n  --- {matn} ---\n")

def natija(matn):
    """Natijani rangli ko'rsatadi"""
    print(f"  >>> {matn}")

def mashq_info(raqam, matn):
    """Mashq haqida ma'lumot"""
    print(f"\n  [MASHQ #{raqam}] {matn}")
    print(f"  {'.' * 50}")


# ═══════════════════════════════════════════════════════════════
#  1-BO'LIM: IF / ELIF / ELSE (Shartli operatorlar)
# ═══════════════════════════════════════════════════════════════

def bolim_1_if_else():
    sarlavha("1-BO'LIM: IF / ELIF / ELSE - Shartli operatorlar")

    # --- 1.1. Oddiy if ---
    kichik_sarlavha("1.1. Oddiy if")

    yosh = 20
    if yosh >= 18:
        natija(f"Yosh: {yosh} - Voyaga yetgan")

    # --- 1.2. if-else ---
    kichik_sarlavha("1.2. if-else")

    harorat = 35
    if harorat > 30:
        natija(f"Harorat {harorat}°C - Issiq!")
    else:
        natija(f"Harorat {harorat}°C - Salqin")

    # --- 1.3. if-elif-else ---
    kichik_sarlavha("1.3. if-elif-else (ko'p shartli)")

    ball = 75
    if ball >= 90:
        baho = "A'lo (5)"
    elif ball >= 75:
        baho = "Yaxshi (4)"
    elif ball >= 60:
        baho = "Qoniqarli (3)"
    else:
        baho = "Qoniqarsiz (2)"

    natija(f"Ball: {ball} -> Baho: {baho}")

    # --- 1.4. Ichma-ich if ---
    kichik_sarlavha("1.4. Ichma-ich (nested) if")

    talaba_yoshi = 22
    talaba_balli = 85
    stipendiya = False

    if talaba_yoshi <= 25:
        if talaba_balli >= 80:
            stipendiya = True
            natija(f"Yosh: {talaba_yoshi}, Ball: {talaba_balli} -> Stipendiya: HA")
        else:
            natija(f"Ball past ({talaba_balli}) -> Stipendiya: YO'Q")
    else:
        natija(f"Yosh katta ({talaba_yoshi}) -> Stipendiya: YO'Q")

    # --- 1.5. Bir qatordagi if (ternary) ---
    kichik_sarlavha("1.5. Bir qatordagi if (ternary operator)")

    son = 15
    tur = "juft" if son % 2 == 0 else "toq"
    natija(f"{son} soni {tur}")

    # --- 1.6. Mantiqiy operatorlar (and, or, not) ---
    kichik_sarlavha("1.6. Mantiqiy operatorlar: and, or, not")

    ism = "Ali"
    yosh = 20
    talaba = True

    if yosh >= 18 and talaba:
        natija(f"{ism} - voyaga yetgan talaba")

    if yosh < 16 or not talaba:
        natija("Ishga qabul qilinmaydi")
    else:
        natija(f"{ism} ishga qabul qilinishi mumkin")

    # --- 1.7. Amaliy misol: Oylik maosh hisobi ---
    kichik_sarlavha("1.7. Amaliy misol: Oylik maosh hisobi")

    ish_staji = 5  # yil
    lavozim = "mutaxassis"
    bazaviy_maosh = 3_000_000  # so'm

    if lavozim == "direktor":
        koeffitsient = 3.0
    elif lavozim == "boshliq":
        koeffitsient = 2.0
    elif lavozim == "mutaxassis":
        koeffitsient = 1.5
    else:
        koeffitsient = 1.0

    if ish_staji > 10:
        staj_ustamasi = 0.3
    elif ish_staji > 5:
        staj_ustamasi = 0.2
    elif ish_staji > 3:
        staj_ustamasi = 0.1
    else:
        staj_ustamasi = 0.0

    maosh = bazaviy_maosh * koeffitsient * (1 + staj_ustamasi)
    natija(f"Lavozim: {lavozim}, Staj: {ish_staji} yil")
    natija(f"Koeffitsient: {koeffitsient}, Ustama: {staj_ustamasi*100}%")
    natija(f"Oylik maosh: {maosh:,.0f} so'm")


# ═══════════════════════════════════════════════════════════════
#  2-BO'LIM: FOR SIKLI
# ═══════════════════════════════════════════════════════════════

def bolim_2_for():
    sarlavha("2-BO'LIM: FOR SIKLI")

    # --- 2.1. Oddiy for ---
    kichik_sarlavha("2.1. Oddiy for - ro'yxat bo'yicha aylanish")

    mevalar = ["olma", "nok", "uzum", "anor", "banan"]
    for meva in mevalar:
        print(f"    Meva: {meva}")

    # --- 2.2. range() bilan for ---
    kichik_sarlavha("2.2. range() bilan for")

    print("  1 dan 10 gacha sonlar kvadrati:")
    for i in range(1, 11):
        print(f"    {i}² = {i**2}")

    # --- 2.3. enumerate() - indeks bilan ---
    kichik_sarlavha("2.3. enumerate() - indeks bilan aylanish")

    shaharlar = ["Toshkent", "Samarqand", "Buxoro", "Xiva", "Urganch"]
    for indeks, shahar in enumerate(shaharlar, 1):
        print(f"    {indeks}. {shahar}")

    # --- 2.4. Ichma-ich for ---
    kichik_sarlavha("2.4. Ichma-ich for - ko'paytirish jadvali")

    print("  Ko'paytirish jadvali (1-5):")
    for i in range(1, 6):
        qator = ""
        for j in range(1, 6):
            qator += f"{i*j:4d}"
        print(f"    {qator}")

    # --- 2.5. for bilan if ---
    kichik_sarlavha("2.5. for + if - filtrlash")

    sonlar = [12, 7, 23, 44, 5, 18, 31, 62, 9, 40]
    juft_sonlar = []
    toq_sonlar = []

    for son in sonlar:
        if son % 2 == 0:
            juft_sonlar.append(son)
        else:
            toq_sonlar.append(son)

    natija(f"Asl ro'yxat:  {sonlar}")
    natija(f"Juft sonlar:  {juft_sonlar}")
    natija(f"Toq sonlar:   {toq_sonlar}")

    # --- 2.6. break va continue ---
    kichik_sarlavha("2.6. break va continue")

    print("  break - birinchi salbiy sonni topish:")
    sonlar = [5, 12, -3, 8, -7, 15]
    for son in sonlar:
        if son < 0:
            natija(f"Birinchi salbiy son topildi: {son}")
            break
        print(f"    Tekshirildi: {son} (musbat)")

    print("\n  continue - faqat musbat sonlarni chiqarish:")
    for son in sonlar:
        if son < 0:
            continue
        print(f"    Musbat: {son}")

    # --- 2.7. List comprehension ---
    kichik_sarlavha("2.7. List comprehension - qisqa yozuv")

    # Oddiy usul
    kvadratlar_oddiy = []
    for x in range(1, 11):
        kvadratlar_oddiy.append(x ** 2)

    # List comprehension
    kvadratlar_qisqa = [x ** 2 for x in range(1, 11)]

    natija(f"Oddiy usul:          {kvadratlar_oddiy}")
    natija(f"List comprehension:  {kvadratlar_qisqa}")

    # Shartli list comprehension
    juft_kvadratlar = [x**2 for x in range(1, 21) if x % 2 == 0]
    natija(f"Juft sonlar kvadrati: {juft_kvadratlar}")

    # --- 2.8. Amaliy misol: Talabalar bahosi ---
    kichik_sarlavha("2.8. Amaliy misol: Talabalar natijalarini tahlil qilish")

    talabalar = [
        {"ism": "Ali", "ball": 92},
        {"ism": "Vali", "ball": 67},
        {"ism": "Guli", "ball": 85},
        {"ism": "Hasan", "ball": 45},
        {"ism": "Dilnoza", "ball": 78},
        {"ism": "Sardor", "ball": 55},
        {"ism": "Malika", "ball": 95},
        {"ism": "Bobur", "ball": 73},
    ]

    jami_ball = 0
    eng_yuqori = {"ism": "", "ball": 0}
    eng_past = {"ism": "", "ball": 100}
    alo_talabalar = []

    for talaba in talabalar:
        jami_ball += talaba["ball"]

        if talaba["ball"] > eng_yuqori["ball"]:
            eng_yuqori = talaba

        if talaba["ball"] < eng_past["ball"]:
            eng_past = talaba

        if talaba["ball"] >= 85:
            alo_talabalar.append(talaba["ism"])

    ortacha = jami_ball / len(talabalar)

    natija(f"Talabalar soni:    {len(talabalar)}")
    natija(f"O'rtacha ball:     {ortacha:.1f}")
    natija(f"Eng yuqori:        {eng_yuqori['ism']} ({eng_yuqori['ball']})")
    natija(f"Eng past:          {eng_past['ism']} ({eng_past['ball']})")
    natija(f"A'lo talabalar:    {', '.join(alo_talabalar)}")


# ═══════════════════════════════════════════════════════════════
#  3-BO'LIM: WHILE SIKLI
# ═══════════════════════════════════════════════════════════════

def bolim_3_while():
    sarlavha("3-BO'LIM: WHILE SIKLI")

    # --- 3.1. Oddiy while ---
    kichik_sarlavha("3.1. Oddiy while - sanagich")

    sanagich = 1
    print("  Sanash:")
    while sanagich <= 5:
        print(f"    {sanagich}", end=" ")
        sanagich += 1
    print()

    # --- 3.2. while bilan yig'indi ---
    kichik_sarlavha("3.2. while bilan yig'indi hisoblash")

    yigindi = 0
    n = 1
    while n <= 100:
        yigindi += n
        n += 1
    natija(f"1 dan 100 gacha sonlar yig'indisi: {yigindi}")

    # --- 3.3. while + break ---
    kichik_sarlavha("3.3. while + break - son topish")

    qidirilayotgan = 42
    tekshirish = 0
    son = 1

    while True:
        tekshirish += 1
        tasodifiy = random.randint(1, 50)
        if tasodifiy == qidirilayotgan:
            natija(f"{qidirilayotgan} soni {tekshirish}-urinishda topildi!")
            break
        if tekshirish > 1000:
            natija(f"1000 urinishda topilmadi")
            break

    # --- 3.4. Fibonacci ketma-ketligi ---
    kichik_sarlavha("3.4. Fibonacci ketma-ketligi (while bilan)")

    a, b = 0, 1
    fibonacci = []
    while a < 100:
        fibonacci.append(a)
        a, b = b, a + b

    natija(f"Fibonacci (100 gacha): {fibonacci}")

    # --- 3.5. Amaliy misol: Kredit kalkulyator ---
    kichik_sarlavha("3.5. Amaliy misol: Kredit kalkulyator")

    kredit_summasi = 10_000_000  # 10 mln so'm
    yillik_foiz = 24  # 24% yillik
    oylik_tolov = 500_000  # oylik to'lov

    oylik_foiz = yillik_foiz / 100 / 12
    qoldiq = kredit_summasi
    jami_tolov = 0
    oy = 0

    print(f"  Kredit: {kredit_summasi:,.0f} so'm, {yillik_foiz}% yillik")
    print(f"  Oylik to'lov: {oylik_tolov:,.0f} so'm")
    print(f"  {'Oy':>4} | {'To`lov':>12} | {'Foiz':>12} | {'Asosiy':>12} | {'Qoldiq':>14}")
    print(f"  {'-'*60}")

    while qoldiq > 0:
        oy += 1
        foiz_tolov = qoldiq * oylik_foiz
        asosiy_tolov = min(oylik_tolov - foiz_tolov, qoldiq)

        if asosiy_tolov <= 0:
            natija("XATO: oylik to'lov foizni ham qoplamaydi!")
            break

        qoldiq -= asosiy_tolov
        jami_tolov += oylik_tolov

        if oy <= 5 or qoldiq <= oylik_tolov:
            print(f"  {oy:4d} | {oylik_tolov:>12,.0f} | {foiz_tolov:>12,.0f} | {asosiy_tolov:>12,.0f} | {qoldiq:>14,.0f}")

        if oy == 6:
            print(f"  {'...':>4} | {'...':>12} | {'...':>12} | {'...':>12} | {'...':>14}")

    natija(f"Jami {oy} oyda to'landi")
    natija(f"Jami to'langan: {jami_tolov:,.0f} so'm")
    natija(f"Ortiqcha to'lov (foiz): {jami_tolov - kredit_summasi:,.0f} so'm")


# ═══════════════════════════════════════════════════════════════
#  4-BO'LIM: MA'LUMOTLAR TUZILMASI (Data Structures)
# ═══════════════════════════════════════════════════════════════

def bolim_4_data_structures():
    sarlavha("4-BO'LIM: MA'LUMOTLAR TUZILMASI")

    # --- 4.1. LIST (Ro'yxat) ---
    kichik_sarlavha("4.1. LIST - Ro'yxat")

    mevalar = ["olma", "nok", "uzum"]
    mevalar.append("anor")         # oxiriga qo'shish
    mevalar.insert(1, "banan")     # 1-pozitsiyaga qo'shish
    mevalar.remove("nok")          # o'chirish

    natija(f"Ro'yxat: {mevalar}")
    natija(f"Uzunligi: {len(mevalar)}")
    natija(f"1-element: {mevalar[0]}")
    natija(f"Oxirgisi: {mevalar[-1]}")
    natija(f"Kesim [1:3]: {mevalar[1:3]}")

    # Sorting
    sonlar = [34, 12, 78, 5, 45, 23]
    natija(f"Asl: {sonlar}")
    natija(f"Tartiblangan: {sorted(sonlar)}")
    natija(f"Teskari: {sorted(sonlar, reverse=True)}")

    # --- 4.2. TUPLE (O'zgarmas ro'yxat) ---
    kichik_sarlavha("4.2. TUPLE - O'zgarmas ro'yxat")

    koordinata = (41.5511, 60.6317)  # Urganch
    natija(f"Urganch koordinatalari: {koordinata}")
    natija(f"Kenglik: {koordinata[0]}, Uzunlik: {koordinata[1]}")

    # Tuple unpacking
    x, y = koordinata
    natija(f"x = {x}, y = {y}")

    # Bir necha qiymat qaytarish
    rang_rgb = (26, 78, 121)
    r, g, b2 = rang_rgb
    natija(f"RGB: R={r}, G={g}, B={b2}")

    # --- 4.3. DICTIONARY (Lug'at) ---
    kichik_sarlavha("4.3. DICTIONARY - Lug'at (kalit-qiymat)")

    talaba = {
        "ism": "Sardor",
        "familiya": "Karimov",
        "yosh": 21,
        "fakultet": "Iqtisodiyot",
        "kurs": 3,
        "baholar": [85, 92, 78, 90]
    }

    natija(f"Ism: {talaba['ism']} {talaba['familiya']}")
    natija(f"Fakultet: {talaba['fakultet']}, Kurs: {talaba['kurs']}")
    natija(f"O'rtacha baho: {sum(talaba['baholar'])/len(talaba['baholar']):.1f}")

    # Lug'at bo'yicha aylanish
    print("\n  Barcha ma'lumotlar:")
    for kalit, qiymat in talaba.items():
        print(f"    {kalit}: {qiymat}")

    # --- 4.4. SET (To'plam) ---
    kichik_sarlavha("4.4. SET - To'plam (takrorlanmaydigan)")

    a_guruh = {"Ali", "Vali", "Guli", "Hasan"}
    b_guruh = {"Guli", "Sardor", "Hasan", "Dilnoza"}

    natija(f"A guruh: {a_guruh}")
    natija(f"B guruh: {b_guruh}")
    natija(f"Kesishma (ikkalasida): {a_guruh & b_guruh}")
    natija(f"Birlashma (hammasi): {a_guruh | b_guruh}")
    natija(f"Faqat A da: {a_guruh - b_guruh}")
    natija(f"Faqat B da: {b_guruh - a_guruh}")

    # --- 4.5. Amaliy misol: OTM ma'lumotlar bazasi ---
    kichik_sarlavha("4.5. Amaliy misol: OTM ma'lumotlar bazasi")

    otmlar = [
        {"nom": "Urganch davlat universiteti", "oqituvchi": 944, "talaba": 25369, "scopus": 950, "salohiyat": 37.3},
        {"nom": "Ma'mun universiteti", "oqituvchi": 279, "talaba": 12226, "scopus": 472, "salohiyat": 60.9},
        {"nom": "Urganch davlat pedagogika instituti", "oqituvchi": 565, "talaba": 7705, "scopus": 41, "salohiyat": 31.5},
        {"nom": "Urganch davlat tibbiyot instituti", "oqituvchi": 208, "talaba": 8301, "scopus": 36, "salohiyat": 36.5},
        {"nom": "RANCH texnologiya universiteti", "oqituvchi": 220, "talaba": 9897, "scopus": 15, "salohiyat": 36.2},
    ]

    print(f"  {'OTM nomi':<40} {'Tal/Oqit':>8} {'1 oqit Scopus':>14} {'Salohiyat':>10}")
    print(f"  {'-'*75}")

    for otm in otmlar:
        nisbat = otm["talaba"] / otm["oqituvchi"]
        scopus_per = otm["scopus"] / otm["oqituvchi"]
        print(f"  {otm['nom']:<40} {nisbat:>8.1f} {scopus_per:>14.3f} {otm['salohiyat']:>9.1f}%")

    # Eng yuqori Scopus
    eng_yuqori_scopus = max(otmlar, key=lambda x: x["scopus"] / x["oqituvchi"])
    natija(f"Eng yuqori 1 o'qituvchiga Scopus: {eng_yuqori_scopus['nom']}")


# ═══════════════════════════════════════════════════════════════
#  5-BO'LIM: FUNKSIYALAR (Functions)
# ═══════════════════════════════════════════════════════════════

def bolim_5_functions():
    sarlavha("5-BO'LIM: FUNKSIYALAR")

    # --- 5.1. Oddiy funksiya ---
    kichik_sarlavha("5.1. Oddiy funksiya")

    def salomlash(ism):
        """Foydalanuvchini kutib olish"""
        return f"Assalomu alaykum, {ism}!"

    natija(salomlash("Sardor"))
    natija(salomlash("Dilnoza"))

    # --- 5.2. Default parametrlar ---
    kichik_sarlavha("5.2. Default (standart) parametrlar")

    def maosh_hisoblash(soat, stavka=50_000, bonus=0):
        """Maoshni hisoblash"""
        return soat * stavka + bonus

    natija(f"160 soat, standart:    {maosh_hisoblash(160):>12,.0f} so'm")
    natija(f"160 soat, 70000 stavka: {maosh_hisoblash(160, 70_000):>12,.0f} so'm")
    natija(f"160 soat + bonus:      {maosh_hisoblash(160, bonus=500_000):>12,.0f} so'm")

    # --- 5.3. Bir necha qiymat qaytarish ---
    kichik_sarlavha("5.3. Bir necha qiymat qaytarish")

    def statistika(sonlar):
        """Ro'yxat statistikasini hisoblash"""
        minimum = min(sonlar)
        maksimum = max(sonlar)
        ortacha = sum(sonlar) / len(sonlar)
        soni = len(sonlar)
        return minimum, maksimum, ortacha, soni

    baholar = [85, 92, 67, 78, 95, 55, 88, 73, 91, 62]
    mn, mx, avg, cnt = statistika(baholar)
    natija(f"Baholar: {baholar}")
    natija(f"Min: {mn}, Max: {mx}, O'rtacha: {avg:.1f}, Soni: {cnt}")

    # --- 5.4. *args va **kwargs ---
    kichik_sarlavha("5.4. *args va **kwargs")

    def yigindi(*sonlar):
        """Ixtiyoriy sondagi argumentlar yig'indisi"""
        return sum(sonlar)

    natija(f"yigindi(1,2,3) = {yigindi(1, 2, 3)}")
    natija(f"yigindi(10,20,30,40,50) = {yigindi(10, 20, 30, 40, 50)}")

    def talaba_info(**malumotlar):
        """Kalit-qiymat juftliklari"""
        natija_str = ""
        for kalit, qiymat in malumotlar.items():
            natija_str += f"{kalit}={qiymat}, "
        return natija_str.rstrip(", ")

    natija(talaba_info(ism="Ali", yosh=20, kurs=3))

    # --- 5.5. Funksiya ichida funksiya ---
    kichik_sarlavha("5.5. Funksiya ichida funksiya (nested)")

    def foiz_hisoblash(asosiy_summa, yillar, yillik_foiz):
        """Murakkab foiz hisoblash"""

        def bir_yillik_osish(summa, foiz):
            return summa * (1 + foiz / 100)

        joriy_summa = asosiy_summa
        for yil in range(yillar):
            joriy_summa = bir_yillik_osish(joriy_summa, yillik_foiz)

        foyda = joriy_summa - asosiy_summa
        return joriy_summa, foyda

    boshlangich = 10_000_000
    natija_summa, foyda = foiz_hisoblash(boshlangich, 5, 15)
    natija(f"Boshlang'ich: {boshlangich:,.0f} so'm")
    natija(f"5 yildan keyin (15%): {natija_summa:,.0f} so'm")
    natija(f"Foyda: {foyda:,.0f} so'm")

    # --- 5.6. Rekursiya ---
    kichik_sarlavha("5.6. Rekursiya (o'zini o'zi chaqirish)")

    def faktorial(n):
        """n! = n * (n-1) * ... * 1"""
        if n <= 1:
            return 1
        return n * faktorial(n - 1)

    for i in range(1, 11):
        print(f"    {i}! = {faktorial(i)}")


# ═══════════════════════════════════════════════════════════════
#  6-BO'LIM: LAMBDA FUNKSIYALAR
# ═══════════════════════════════════════════════════════════════

def bolim_6_lambda():
    sarlavha("6-BO'LIM: LAMBDA FUNKSIYALAR")

    # --- 6.1. Oddiy lambda ---
    kichik_sarlavha("6.1. Oddiy lambda")

    # Oddiy funksiya
    def kvadrat_oddiy(x):
        return x ** 2

    # Lambda versiyasi
    kvadrat = lambda x: x ** 2

    natija(f"kvadrat_oddiy(5) = {kvadrat_oddiy(5)}")
    natija(f"kvadrat(5) = {kvadrat(5)}")

    # Ko'p parametrli
    yigindi = lambda a, b: a + b
    kopaytirish = lambda a, b: a * b

    natija(f"yigindi(3, 7) = {yigindi(3, 7)}")
    natija(f"kopaytirish(4, 5) = {kopaytirish(4, 5)}")

    # --- 6.2. Lambda + sorted ---
    kichik_sarlavha("6.2. Lambda + sorted (tartiblash)")

    talabalar = [
        ("Ali", 85), ("Vali", 92), ("Guli", 67),
        ("Hasan", 95), ("Dilnoza", 78), ("Sardor", 88)
    ]

    # Ball bo'yicha tartiblash
    ball_boyicha = sorted(talabalar, key=lambda x: x[1], reverse=True)
    print("  Ball bo'yicha (yuqoridan pastga):")
    for ism, ball in ball_boyicha:
        print(f"    {ism}: {ball}")

    # Ism bo'yicha tartiblash
    ism_boyicha = sorted(talabalar, key=lambda x: x[0])
    print("\n  Ism bo'yicha (alifbo):")
    for ism, ball in ism_boyicha:
        print(f"    {ism}: {ball}")

    # --- 6.3. Lambda + map ---
    kichik_sarlavha("6.3. Lambda + map (o'zgartirish)")

    sonlar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    kvadratlar = list(map(lambda x: x**2, sonlar))
    natija(f"Asl:       {sonlar}")
    natija(f"Kvadratlar: {kvadratlar}")

    # Haroratni Celsius -> Fahrenheit
    celsius = [0, 10, 20, 25, 30, 37, 100]
    fahrenheit = list(map(lambda c: round(c * 9/5 + 32, 1), celsius))
    natija(f"Celsius:    {celsius}")
    natija(f"Fahrenheit: {fahrenheit}")

    # --- 6.4. Lambda + filter ---
    kichik_sarlavha("6.4. Lambda + filter (filtrlash)")

    sonlar = list(range(1, 21))
    juft = list(filter(lambda x: x % 2 == 0, sonlar))
    toq = list(filter(lambda x: x % 2 != 0, sonlar))
    uch_karrali = list(filter(lambda x: x % 3 == 0, sonlar))

    natija(f"Barcha:     {sonlar}")
    natija(f"Juft:       {juft}")
    natija(f"Toq:        {toq}")
    natija(f"3 ga bo'linadigan: {uch_karrali}")

    # --- 6.5. Lambda + reduce ---
    kichik_sarlavha("6.5. Lambda + reduce (jamlash)")

    from functools import reduce

    sonlar = [1, 2, 3, 4, 5]
    yigindi = reduce(lambda a, b: a + b, sonlar)
    kopaytma = reduce(lambda a, b: a * b, sonlar)

    natija(f"Sonlar: {sonlar}")
    natija(f"Yig'indi (reduce): {yigindi}")
    natija(f"Ko'paytma (reduce): {kopaytma}")

    # --- 6.6. Amaliy misol: OTM reytingi ---
    kichik_sarlavha("6.6. Amaliy misol: Lambda bilan OTM reytingi")

    otmlar = [
        {"nom": "UrDU", "scopus": 950, "oqituvchi": 944, "salohiyat": 37.3},
        {"nom": "Ma'mun", "scopus": 472, "oqituvchi": 279, "salohiyat": 60.9},
        {"nom": "UrDPI", "scopus": 41, "oqituvchi": 565, "salohiyat": 31.5},
        {"nom": "UrDTI", "scopus": 36, "oqituvchi": 208, "salohiyat": 36.5},
        {"nom": "RANCH", "scopus": 15, "oqituvchi": 220, "salohiyat": 36.2},
    ]

    # 1 o'qituvchiga Scopus hisoblash (lambda + map)
    otmlar_bilan_nisbat = list(map(
        lambda otm: {**otm, "scopus_per": round(otm["scopus"] / otm["oqituvchi"], 3)},
        otmlar
    ))

    # Reyting tuzish (lambda + sorted)
    reyting = sorted(otmlar_bilan_nisbat, key=lambda x: x["scopus_per"], reverse=True)

    print(f"  {'O`rin':>5} {'OTM':<10} {'Scopus':>7} {'O`qit.':>7} {'1 o`qit.ga':>11} {'Salohiyat':>10}")
    print(f"  {'-'*55}")
    for i, otm in enumerate(reyting, 1):
        print(f"  {i:>5} {otm['nom']:<10} {otm['scopus']:>7} {otm['oqituvchi']:>7} {otm['scopus_per']:>11.3f} {otm['salohiyat']:>9.1f}%")

    # Yuqori salohiyatli OTMlarni filtrlash
    yuqori = list(filter(lambda x: x["salohiyat"] > 35, otmlar))
    natija(f"Salohiyati 35% dan yuqori: {[o['nom'] for o in yuqori]}")


# ═══════════════════════════════════════════════════════════════
#  7-BO'LIM: AMALIY LOYIHA - Barchasini birlashtirish
# ═══════════════════════════════════════════════════════════════

def bolim_7_loyiha():
    sarlavha("7-BO'LIM: YAKUNIY LOYIHA - Talabalar Boshqaruv Tizimi")

    # Ma'lumotlar bazasi (list of dicts)
    talabalar_bazasi = [
        {"id": 1, "ism": "Karimov Sardor", "guruh": "IQ-21", "baholar": [85, 92, 78, 90, 88]},
        {"id": 2, "ism": "Aliyeva Dilnoza", "guruh": "IQ-21", "baholar": [95, 88, 92, 97, 91]},
        {"id": 3, "ism": "Hasanov Bobur", "guruh": "IQ-22", "baholar": [67, 72, 55, 63, 70]},
        {"id": 4, "ism": "Yusupova Malika", "guruh": "IQ-21", "baholar": [78, 82, 75, 80, 85]},
        {"id": 5, "ism": "Raximov Jasur", "guruh": "IQ-22", "baholar": [45, 52, 48, 55, 40]},
        {"id": 6, "ism": "Toshmatova Gulnora", "guruh": "IQ-22", "baholar": [92, 95, 88, 90, 93]},
        {"id": 7, "ism": "Normatov Anvar", "guruh": "IQ-21", "baholar": [73, 68, 75, 70, 72]},
        {"id": 8, "ism": "Qodirov Sherzod", "guruh": "IQ-22", "baholar": [88, 85, 90, 82, 87]},
    ]

    # --- Funksiyalar ---
    def ortacha_ball(baholar):
        """O'rtacha baho hisoblash"""
        return sum(baholar) / len(baholar) if baholar else 0

    def baho_aniqlash(ball):
        """Baho aniqlash (if-elif-else)"""
        if ball >= 90:
            return "A'lo"
        elif ball >= 75:
            return "Yaxshi"
        elif ball >= 60:
            return "Qoniqarli"
        else:
            return "Qoniqarsiz"

    def stipendiya_haqmi(ball):
        """Stipendiya miqdori (lambda alternative)"""
        miqdorlar = {
            "A'lo": 1_000_000,
            "Yaxshi": 700_000,
            "Qoniqarli": 500_000,
            "Qoniqarsiz": 0
        }
        return miqdorlar.get(baho_aniqlash(ball), 0)

    # --- Hisoblar ---
    kichik_sarlavha("Barcha talabalar hisoboti")

    print(f"  {'ID':>3} {'Ism':<22} {'Guruh':<7} {'O`rtacha':>8} {'Baho':<12} {'Stipendiya':>12}")
    print(f"  {'-'*70}")

    jami_stipendiya = 0
    for talaba in talabalar_bazasi:
        avg = ortacha_ball(talaba["baholar"])
        baho = baho_aniqlash(avg)
        stip = stipendiya_haqmi(avg)
        jami_stipendiya += stip

        print(f"  {talaba['id']:>3} {talaba['ism']:<22} {talaba['guruh']:<7} {avg:>8.1f} {baho:<12} {stip:>12,.0f}")

    # --- Guruh bo'yicha tahlil (for + if + dict) ---
    kichik_sarlavha("Guruhlar bo'yicha tahlil")

    guruhlar = {}
    for talaba in talabalar_bazasi:
        guruh = talaba["guruh"]
        avg = ortacha_ball(talaba["baholar"])

        if guruh not in guruhlar:
            guruhlar[guruh] = {"talabalar": 0, "jami_ball": 0, "alo": 0}

        guruhlar[guruh]["talabalar"] += 1
        guruhlar[guruh]["jami_ball"] += avg
        if avg >= 85:
            guruhlar[guruh]["alo"] += 1

    for guruh, info in guruhlar.items():
        ortacha = info["jami_ball"] / info["talabalar"]
        natija(f"{guruh}: {info['talabalar']} talaba, O'rtacha: {ortacha:.1f}, A'lochilar: {info['alo']}")

    # --- Lambda bilan reyting ---
    kichik_sarlavha("Reyting (lambda + sorted)")

    reyting = sorted(
        talabalar_bazasi,
        key=lambda t: ortacha_ball(t["baholar"]),
        reverse=True
    )

    print("  Top talabalar reytingi:")
    for orin, talaba in enumerate(reyting, 1):
        avg = ortacha_ball(talaba["baholar"])
        print(f"    {orin}-o'rin: {talaba['ism']} ({avg:.1f} ball)")

    # --- Set bilan noyob guruhlar ---
    noyob_guruhlar = set(t["guruh"] for t in talabalar_bazasi)
    natija(f"Noyob guruhlar: {noyob_guruhlar}")

    # --- Umumiy statistika ---
    kichik_sarlavha("Umumiy statistika")

    barcha_ortachalar = list(map(lambda t: ortacha_ball(t["baholar"]), talabalar_bazasi))
    eng_yuqori = max(barcha_ortachalar)
    eng_past = min(barcha_ortachalar)
    umumiy_ortacha = sum(barcha_ortachalar) / len(barcha_ortachalar)

    qoniqarsiz = len(list(filter(lambda x: x < 60, barcha_ortachalar)))
    alochilar = len(list(filter(lambda x: x >= 85, barcha_ortachalar)))

    natija(f"Jami talabalar:     {len(talabalar_bazasi)}")
    natija(f"Umumiy o'rtacha:    {umumiy_ortacha:.1f}")
    natija(f"Eng yuqori ball:    {eng_yuqori:.1f}")
    natija(f"Eng past ball:      {eng_past:.1f}")
    natija(f"A'lochilar soni:    {alochilar}")
    natija(f"Qoniqarsizlar:      {qoniqarsiz}")
    natija(f"Jami stipendiya:    {jami_stipendiya:,.0f} so'm")


# ═══════════════════════════════════════════════════════════════
#  ASOSIY MENYU
# ═══════════════════════════════════════════════════════════════

def asosiy_menyu():
    """Dasturning asosiy menyusi"""
    print()
    chiziq("═", 60)
    print("  PYTHON ASOSLARI - BOSHLANG'ICHLAR UCHUN")
    print("  Interactive Learning Program v1.0")
    chiziq("═", 60)

    bolimlar = {
        "1": ("IF / ELIF / ELSE - Shartli operatorlar", bolim_1_if_else),
        "2": ("FOR sikli", bolim_2_for),
        "3": ("WHILE sikli", bolim_3_while),
        "4": ("Ma'lumotlar tuzilmasi (list, dict, tuple, set)", bolim_4_data_structures),
        "5": ("Funksiyalar (functions)", bolim_5_functions),
        "6": ("Lambda funksiyalar", bolim_6_lambda),
        "7": ("Yakuniy loyiha - Barchasini birlashtirish", bolim_7_loyiha),
        "0": ("Hammasini ketma-ket ishga tushirish", None),
    }

    print("\n  Bo'limlar:")
    for raqam, (nomi, _) in bolimlar.items():
        print(f"    [{raqam}] {nomi}")

    print(f"\n    [q] Chiqish")
    print()

    tanlov = input("  Bo'limni tanlang (0-7, q): ").strip().lower()

    if tanlov == "q":
        print("\n  Dastur yakunlandi. Omad!\n")
        return False

    if tanlov == "0":
        for raqam in ["1", "2", "3", "4", "5", "6", "7"]:
            bolimlar[raqam][1]()
        return True

    if tanlov in bolimlar and bolimlar[tanlov][1]:
        bolimlar[tanlov][1]()
        return True

    print("  Noto'g'ri tanlov! Qaytadan urinib ko'ring.")
    return True


# ═══════════════════════════════════════════════════════════════
#  DASTURNI ISHGA TUSHIRISH
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    davom = True
    while davom:
        davom = asosiy_menyu()
        if davom:
            input("\n  [Enter] bosing davom etish uchun...")
