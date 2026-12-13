"""Kalkulator Interaktif CLI — Proyek Akhir Praktikum Git & GitHub."""
from operasi import tambah, kurang, kali, bagi


def baca_angka(prompt):
    while True:
        teks = input(prompt).strip()
        try:
            return float(teks)
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar (mis. 12 atau 3.5).")


def tampilkan_menu():
    print("\n=== Kalkulator Interaktif ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("5. Riwayat")
    print("0. Keluar")


def tampilkan_riwayat(riwayat):
    print("\n--- Riwayat Perhitungan ---")
    if not riwayat:
        print("Belum ada riwayat perhitungan.")
        return
    for idx, catatan in enumerate(riwayat, start=1):
        print(f"{idx}. {catatan}")


def main():
    ops = {"1": ("+", tambah), "2": ("-", kurang), "3": ("*", kali), "4": ("/", bagi)}
    riwayat = []
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih telah menggunakan Kalkulator Interaktif.")
            break
        if pilihan == "5":
            tampilkan_riwayat(riwayat)
        elif pilihan in ops:
            simbol, fn = ops[pilihan]
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            try:
                hasil = fn(a, b)
                teks = f"{a} {simbol} {b} = {hasil}"
                riwayat.append(teks)
                print(f"Hasil: {teks}")
            except ZeroDivisionError as err:
                print(f"Error: {err}")
        else:
            print("Pilihan belum tersedia atau tidak dikenal.")


if __name__ == "__main__":
    main()
