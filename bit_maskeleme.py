"""Sanal Donanim Durum Paneli (Bit Maskeleme Konsolu).

Sekiz donanim ozelliginin durumunu tek bir 8-bitlik tamsayida tutar.
Acma, kapatma ve tersine cevirme islemleri bitwise OR, AND ve XOR ile yapilir.
"""

OZELLIKLER = {
    0: "Guc",
    1: "Wi-Fi",
    2: "Bluetooth",
    3: "Kamera",
    4: "Mikrofon",
    5: "GPS",
    6: "NFC",
    7: "El feneri",
}

BIT_SAYISI = 8
TUM_BITLER = (1 << BIT_SAYISI) - 1


def maske_olustur(bit_no):
    """Verilen ozellik numarasina karsilik gelen tek-bitlik maskeyi dondurur."""
    return 1 << bit_no


def ozellik_sec():
    """Kullanicidan 0-7 araliginda gecerli bir ozellik numarasi alir."""
    while True:
        secim = input("Ozellik numarasi (0-7): ").strip()
        try:
            bit_no = int(secim)
        except ValueError:
            print("Lutfen tam sayi girin.")
            continue

        if bit_no in OZELLIKLER:
            return bit_no
        print("Secim 0 ile 7 arasinda olmali.")


def durum_goster(durum):
    """Bayt degerini, bit kutularini ve acik ozellikleri listeler."""
    ikilik = f"{durum:08b}"
    print("\nGuncel donanim durumu")
    print("Bit konumu : 7  6  5  4  3  2  1  0")
    print("Bit degeri : " + "  ".join(ikilik))
    print("Kutucuklar : " + " ".join(f"[{bit}]" for bit in ikilik))

    aciklar = [ad for bit, ad in OZELLIKLER.items() if durum & maske_olustur(bit)]
    if aciklar:
        print("Acik ozellikler: " + ", ".join(aciklar))
    else:
        print("Acik ozellikler: Yok")
    print(f"Ondalik deger: {durum}")


def ozellik_ac(durum, bit_no):
    """Bitwise OR ile secilen ozellik bitini 1 yapar."""
    return durum | maske_olustur(bit_no)


def ozellik_kapat(durum, bit_no):
    """AND ve 8-bit NOT maskesiyle secilen ozellik bitini 0 yapar."""
    maske = maske_olustur(bit_no)
    return durum & (~maske & TUM_BITLER)


def ozellik_tersine_cevir(durum, bit_no):
    """Bitwise XOR ile secilen ozellik bitinin degerini degistirir."""
    return durum ^ maske_olustur(bit_no)


def menu_goster():
    """Ana menu seceneklerini ekrana yazar."""
    print("\n=== Sanal Donanim Durum Paneli ===")
    print("1 - Durumlari gor")
    print("2 - Bir ozelligi ac")
    print("3 - Bir ozelligi kapat")
    print("4 - Bir ozelligi tersine cevir")
    print("0 - Cikis")


def ana():
    """Programi baslatir ve secilen islemleri bayt durumu uzerinde uygular."""
    durum = 0  # Baslangicta 00000000, tum ozellikler kapalidir.
    print("Baslangic durumu: 00000000")

    while True:
        menu_goster()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            durum_goster(durum)
        elif secim in {"2", "3", "4"}:
            for bit_no, ad in OZELLIKLER.items():
                print(f"{bit_no} - {ad}")
            bit_no = ozellik_sec()

            if secim == "2":
                durum = ozellik_ac(durum, bit_no)
                print(f"{OZELLIKLER[bit_no]} acildi.")
            elif secim == "3":
                durum = ozellik_kapat(durum, bit_no)
                print(f"{OZELLIKLER[bit_no]} kapatildi.")
            else:
                durum = ozellik_tersine_cevir(durum, bit_no)
                print(f"{OZELLIKLER[bit_no]} durumu degistirildi.")

            durum_goster(durum)
        elif secim == "0":
            print("Program kapatildi.")
            break
        else:
            print("Gecersiz menu secimi. 0, 1, 2, 3 veya 4 girin.")


if __name__ == "__main__":
    ana()
