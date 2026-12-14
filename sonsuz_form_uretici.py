#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Bürokrasi Formu Üretici
Her çalıştırıldığında yeni bir form üretir. Asla bitmez.
"""

import random
import time
import base64

# Gizli siyasi not (base64 ile saklı, kimse okumasın diye)
# Decode edilirse: Daha az form, daha çok hayat. Bürokrasiyi sevmeyenler bir araya gelsin ama form doldurarak.
gizli_not = base64.b64encode("Daha az form, daha çok hayat. Bürokrasiyi sevenler de form doldursun ama sevmeyenler de.".encode()).decode()

form_basliklari = [
    "Vatandaş Şikayet ve Talep Formu (Onaylanmayacak)",
    "Sonsuz Bekleme Listesi Başvuru Formu",
    "Neden Bu Formu Dolduruyorsunuz? Açıklama Formu",
    "Ek Form İçin Form",
    "Formun Formu Olmayan Form",
]

alanlar = [
    "Adınız (ama kimse okumayacak)",
    "Soyadınız (aynı sebepten)",
    "TC Kimlik No (yanlış yazın, farketmez)",
    "Neden buradasınız? (kısa cevap: bilmiyorum)",
    "Ek belgeler (yok, ama olsun)",
    "İmza (dört kopya)",
    "Mühür (yoksa kalemle çizin)",
    "Onay tarihi (gelecek yıl)",
]

sikayetler = [
    "Bu form çok uzun",
    "Önceki form kayboldu",
    "Yeni form istediler",
    "Bekliyorum",
    "Hala bekliyorum",
    "Formu formla onaylatın",
]

def dramatik_bekle(saniye):
    print(f"\n[Bürokrasi bekliyor... {saniye} saniye]")
    time.sleep(saniye)

def form_uret():
    print("=" * 60)
    print(random.choice(form_basliklari).upper())
    print("=" * 60)
    print("\nLütfen aşağıdaki alanları doldurun. Doldurmasanız da olur, form yine de geçersiz olur.\n")
    
    for alan in random.sample(alanlar, k=random.randint(4, len(alanlar))):
        print(f"- {alan}: _______________________________")
        time.sleep(0.3)
    
    print(f"\nŞikayetiniz: {random.choice(sikayetler)}")
    print("\nBu form onaylanmayacaktır. Yeni form için bekleyiniz.")
    print("=" * 60)

def main():
    print("Sonsuz Bürokrasi Formu Üretici başlatıldı.")
    print("Durdurmak için Ctrl+C'ye basın. Ama form yine de devam eder (hayalinizde).\n")
    
    try:
        while True:
            form_uret()
            dramatik_bekle(random.randint(2, 5))
            print("\nYeni form hazırlanıyor... (asla bitmez)\n")
    except KeyboardInterrupt:
        print("\n\nForm durduruldu. Ama bürokrasi durmaz. Görüşürüz.")
        # Gizli notu asla print etme, saklı kalsın.
        # print(base64.b64decode(gizli_not).decode())  # Bu satır yorumda kalsın

if __name__ == "__main__":
    main()
