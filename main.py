# Pitch: jangan jual dingin ke penguin — ia sudah tinggal di dalamnya.
# Jual es sebagai properti pribadi: sebongkah gunung es eksklusif dengan
# pemandangan laut, tanpa tetangga berisik dan tanpa antrean. Komedinya ada
# di nada salesman properti mewah yang percaya diri menawarkan barang yang
# sebenarnya tidak dibutuhkan pembeli — dan belokannya justru masuk akal:
# alasan membelinya nyata (privasi, gengsi, tidak berbagi dengan koloni),
# lengkap dengan sertifikat atas nama si penguin sebelum koloni sadar.

# Kenapa pitch ini meyakinkan: esnya sendiri tidak dijual sebagai es — ia
# dijual sebagai status. Penguin tidak butuh es, tapi ia butuh ruang yang
# tidak perlu dibagi: privasi dari koloni yang berisik, pemandangan yang
# tidak bisa diklaim tetangga, dan nama di sertifikat sebelum orang lain
# sempat berebut. Sudut "properti pribadi" bekerja justru karena ia
# menghindari tiga jebakan lelucon yang sudah usang — salju, dingin, dan
# ikan — dan menggantinya dengan logika yang terasa masuk akal bagi
# pembeli: bukan "kamu butuh ini", melainkan "kamu pantas punya ini
# sendiri, dan orang lain belum sempat memilikinya".

LINE = "Sir, this isn't ice — it's a private iceberg: oceanfront view, no noisy neighbours, no queue at the buffet, and the deed's in your name before the colony even notices."

if __name__ == "__main__":
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
