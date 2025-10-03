1 dan 20 gacha bo‘lgan toq sonlarni ekranga chiqarish
for son in range(1, 21):
    if son % 2 != 0:
        print(son)

2 Foydalanuvchidan 5 ta son olib, ularning yig‘indisini topish
yigindi = 0
for i in range(5):
    son = int(input(f"{i+1}-sonni kiriting: "))
    yigindi += son
print("Yig‘indi:", yigindi)

3 Matndagi faqat unli harflarni chiqarish (for va if)

(Masalan, "Assalomu alaykum" kiritilganda → a, o, u va h.k.)

matn = input("Matn kiriting: ")
unlilar = "aeiouAEIOUаоэеиуюяўуүўії"
for harf in matn:
    if harf in unlilar:
        print(harf)

4 Foydalanuvchidan son olib, uning faktorialini hisoblash (for)
n = int(input("Son kiriting: "))
faktorial = 1
for i in range(1, n + 1):
    faktorial *= i
print("Faktorial:", faktorial)

5 Berilgan ro‘yxatda faqat musbat sonlarni chiqarish
royxat = [5, -3, 0, 12, -7, 8]
for son in royxat:
    if son > 0:
        print(son)




