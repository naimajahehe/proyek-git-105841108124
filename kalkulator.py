"""Kalkulator Interaktif CLI — Proyek Akhir Praktikum Git & GitHub."""
from operasi import tambah, kurang, kali, bagi


def tampilkan_menu():
    print("\n=== Kalkulator Interaktif (4 Operasi Dasar) ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("5. Riwayat")
    print("0. Keluar")


def main():
    ops = {"1": ("+", tambah), "2": ("-", kurang), "3": ("*", kali), "4": ("/", bagi)}
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih telah menggunakan Kalkulator Interaktif.")
            break
        if pilihan in ops:
            simbol, fn = ops[pilihan]
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            try:
                hasil = fn(a, b)
                print(f"Hasil: {a} {simbol} {b} = {hasil}")
            except ZeroDivisionError as err:
                print(f"Error: {err}")
        else:
            print("Pilihan belum tersedia atau tidak dikenal.")


if __name__ == "__main__":
    main()
