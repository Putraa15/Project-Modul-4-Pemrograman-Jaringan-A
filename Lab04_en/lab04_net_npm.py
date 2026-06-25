#!/usr/bin/python
"""
Praktikum 4: Network Interfaces Inspection (Windows Pure Socket Version)
Modifikasi: Menggunakan 100% pustaka bawaan socket untuk stabilitas penuh di Windows.
"""

import socket
import sys


def get_hostinfo():
    """Mengembalikan tuple: (hostname, primary IPv4 address)."""
    host_name = socket.gethostname()  
    try:
        # Trik membuat socket UDP sementara untuk memancing IP interface aktif utama
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('8.8.8.8', 80))
            ip_address = s.getsockname()[0]
    except Exception:
        try:
            ip_address = socket.gethostbyname(host_name)
        except Exception:
            ip_address = '127.0.0.1'
    return host_name, ip_address


def check_internet_status():
    """MODIFIKASI: Memeriksa apakah komputer terhubung ke internet luar (DNS Google)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            s.connect(('8.8.8.8', 53))
        return "TERHUBUNG KE INTERNET"
    except Exception:
        return "LOKAL ONLY / TIDAK TERHUBUNG INTERNET"


def tampilkan_semua_info():
    """MODIFIKASI: Menampilkan semua alamat IP aktif yang terikat di Windows Anda."""
    host, ip = get_hostinfo()
    print("\n========================================================")
    print(f"{'Nama Host':<15}: {host}")
    print(f"{'IP Utama Aktif':<15}: {ip}")
    print(f"{'Status Koneksi':<15}: {check_internet_status()}")
    print("========================================================")
    
    print('\nDaftar Alamat IPv4 Lokal yang Terdeteksi di Windows:')
    print("-" * 56)
    
    # Menampilkan localhost loopback standard
    print(" -> Loopback Address : 127.0.0.1")
    
    try:
        # Mendapatkan seluruh daftar IP (Wi-Fi, LAN, Virtual) dari hostname Windows
        all_ips = socket.gethostbyname_ex(host)[2]
        for ip_addr in all_ips:
            if ip_addr != ip:
                print(f" -> Interface Alternatif : {ip_addr}")
            else:
                print(f" -> Interface Utama (Wi-Fi/LAN) : {ip_addr} *")
    except Exception as e:
        print(f"[!] Gagal mengambil daftar IP tambahan: {e}")
    print("-" * 56)


def menu_interaktif():
    """Menu CLI Utama Modul 4."""
    while True:
        print("\n=== UTALITAS INSPEKSI JARINGAN MODUL 4 (PURE SOCKET) ===")
        print("1. Tampilkan Semua Informasi Jaringan")
        print("2. Cek Status Koneksi Internet")
        print("3. Keluar")
        print("========================================================")
        
        pilihan = input("Pilih menu (1-3): ").strip()
        
        if pilihan == "1":
            tampilkan_semua_info()
        elif pilihan == "2":
            print(f"\n[*] Status Jaringan Internet Anda: {check_internet_status()}")
        elif pilihan == "3":
            print("\nKeluar dari program. Modul 4 Sukses Selesai!")
            break
        else:
            print("[!] Pilihan tidak valid, silakan coba lagi.")


if __name__ == '__main__':
    try:
        menu_interaktif()
    except Exception as e:
        print(f'Error: {e}')
        sys.exit(1)