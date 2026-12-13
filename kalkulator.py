"""Kalkulator Interaktif CLI — Proyek Akhir Praktikum Git & GitHub."""
from operasi import tambah, kurang


def tampilkan_menu():
    print("\n=== Kalkulator Interaktif ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("5. Riwayat")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih telah menggunakan Kalkulator Interaktif.")
            break
        if pilihan in ("1", "2"):
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            hasil = tambah(a, b) if pilihan == "1" else kurang(a, b)
            simbol = "+" if pilihan == "1" else "-"
            print(f"Hasil: {a} {simbol} {b} = {hasil}")
        else:
            print("Pilihan belum tersedia atau tidak dikenal.")


if __name__ == "__main__":
    main()
