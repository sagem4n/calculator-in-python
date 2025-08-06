print("Oddiy kalkulyator")
print("Amallar: + - * /")

son1 = float(input("1-sonni kiriting: "))
amal = input("Amallar tanlang (+, -,, *, /): ")
son2 = float(input("2-sonni kiririting: "))

if amal == '+':
    natija = son1 + son2
elif amal == '-':
    natija = son1 - son2
elif amal == '*':
    natija = son1 * son2
elif amal == '/':
    if  son2 != 0:
        natija = son1 / son2
    else:
        natija = "0 ga bo'lish mumkin emas!"
else:
    natija = "Noto'g'ri amal tanlandi!"

print("Natija:", natija)
