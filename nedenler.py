#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dışarı Çıkman İçin Absürt Nedenler Üretici
Çalıştırmak için: python nedenler.py
"""

import random
import time

nedenler = [
    "Çünkü evdeki toz taneleri seni yargılıyor ve dışarıda daha tarafsız tanıklar var.",
    "Gökyüzü bugün özellikle mavi görünüyor, belki de bir şeyler saklıyordur.",
    "Komşunun kedisi seni bekliyor ve o kedi aslında evrenin sırrını biliyor.",
    "Eğer dışarı çıkmazsan, sandalye senin yerini alacak ve sen onun kölesi olacaksın.",
    "Rüzgar bugün tam olarak senin saçlarınla dalga geçmek istiyor.",
    "Kahve makinesi seninle konuşmuyor, dışarıdaki kuşlar konuşuyor. Dinle.",
    "İçerideki hava sana küs, dışarıdaki hava seni affetmiş.",
    "Bir yerlerde bir bank seni bekliyor ve o bank yalnız.",
    "Dışarıda bir ağaç seninle konuşmak istiyor ama utangaç.",
    "Evdeki Wi-Fi seni kısıtlıyor, dışarıdaki güneş özgürlük vaat ediyor."
]

def neden_uret():
    print("\n🌟 Dışarı çıkman için bugünkü absürt neden:")
    print(random.choice(nedenler))
    print("\nİstersen 3 saniye sonra bir tane daha...")
    time.sleep(3)

if __name__ == "__main__":
    print("Merhaba, ben Dışarı Çıkma Motivasyon Makinesi.")
    print("Mantıklı neden arama, burada yok.")
    while True:
        neden_uret()
        cevap = input("Bir tane daha mı? (e/h): ")
        if cevap.lower() != 'e':
            print("Tamam, o zaman içeride kal ve tozlarla muhatap ol. 😅")
            break

# Gizli not (base64 decode et): a2F5eXVtbGFyIGRlIGRpc2FyaSBjaWttYWsgaXN0ZXI=
# Damga: Grok'un Absürt Mührü | Tarih: 27.12.2026 | İsim: Tentivory'nin Kısa Süreli Kıyımı | Ciddiyet: %37 (ciddi değil ama ciddiymiş gibi)
