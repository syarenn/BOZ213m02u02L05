# m02u02L05 (Yaşam Rakamı)

date = input("Doğum tarihinizi girin (şu formatta: YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")

if len(date) != 8 or not date.isdigit():
    print("Geçersiz doğum tarihi!")
else:
    # Tarihte birden fazla rakam varsa...
    while len(date) > 1:

        total = 0

        # Tüm rakamların toplamını hesapla.
        for digit in date:
            total += int(digit)

        # Sonucu string içinde sakla.
        date = str(total)

    print("Yaşam Rakamınız: " + date)
