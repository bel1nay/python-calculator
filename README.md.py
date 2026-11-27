# python-calculator
print("4 İSLEMLİ HESAP MAKİNESİ")
sayi1=float(input("1.sayiyi giriniz:"))
sayi2=float(input("2.sayiyi giriniz:"))
print("\nislemler:+,-,*,/")
islem=input("hangi islemi yapıcaksınız(+,-,*,/:)")

if(islem=="+"):
     sonuc=sayi1+sayi2
     print(sonuc)

elif(islem=="-"):
    sonuc=sayi1-sayi2
    print(sonuc)
    
elif(islem=="*"):
    sonuc=sayi1*sayi2
    print(sonuc)
    
elif(islem=="/"):
     if sayi2 !=0
    sonuc=sayi1/sayi2
    print(sonuc)
else:
     print("Bir sayı sıfıra bölünemez!")
    
else:
    print("Hatali giris yaptiniz")
