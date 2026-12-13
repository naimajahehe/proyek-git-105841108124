"""Kalkulator Interaktif CLI — Proyek Akhir Praktikum Git & GitHub."""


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
        print("Pilihan belum tersedia atau tidak dikenal.")


if __name__ == "__main__":
    main()
