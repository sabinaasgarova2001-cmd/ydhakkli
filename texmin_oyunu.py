import random

print("Salam! Təxmin oyununa xoş gəlmisiniz!")
print("Mən 1-dən 100-ə qədər bir rəqəm seçdim. Sən onu tapmalısan.")

# Kompüterin seçdiyi rəqəm
sirrli_reqem = random.randint(1, 100)

# Təxminlərin sayı
cehd = 0

while True:
    istifadeci_reqemi = input("Rəqəminizi daxil edin: ")

    # İstifadəçi rəqəm daxil edib-etmədiyini yoxlayırıq
    if not istifadeci_reqemi.isdigit():
        print("Zəhmət olmasa, yalnız rəqəm daxil edin.")
        continue

    istifadeci_reqemi = int(istifadeci_reqemi)
    cehd += 1

    if istifadeci_reqemi < sirrli_reqem:
        print("Yuxarı! Daha böyük rəqəm sınayın.")
    elif istifadeci_reqemi > sirrli_reqem:
        print("Aşağı! Daha kiçik rəqəm sınayın.")
    else:
        print(f"Təbriklər! {cehd} cəhdə rəqəmi tapdınız!")
        break
