"""Modul operasi aritmetika untuk Kalkulator Interaktif."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ZeroDivisionError("Pembagi tidak boleh nol.")
    return round(a / b, 4)
