import random
import time
from collections import Counter, defaultdict
from colorama import init, Fore, Back, Style
from pyfiglet import Figlet
import os
import sys

init(autoreset=True)

# --- Data Shio Lengkap ---
shio_data = {
    1: [1, 13, 25, 37, 49, 61, 73, 85, 97],
    2: [2, 14, 26, 38, 50, 62, 74, 86, 98],
    3: [3, 15, 27, 39, 51, 63, 75, 87, 99],
    4: [4, 16, 28, 40, 52, 64, 76, 88, 00],
    5: [5, 17, 29, 41, 53, 65, 77, 89],
    6: [6, 18, 30, 42, 54, 66, 78, 90],
    7: [7, 19, 31, 43, 55, 67, 79, 91],
    8: [8, 20, 32, 44, 56, 68, 80, 92],
    9: [9, 21, 33, 45, 57, 69, 81, 93],
    10: [10, 22, 34, 46, 58, 70, 82, 94],
    11: [11, 23, 35, 47, 59, 71, 83, 95],
    12: [12, 24, 36, 48, 60, 72, 84, 96]
}

# --- Cyber Hollywood Banner ---
def cyber_banner():
    f = Figlet(font='cyberlarge')
    print(Fore.CYAN + f.renderText("2D GENERATOR PRO"))
    print(Fore.RED + "====================================")
    print(Fore.YELLOW + ">> 25 PRNG Murni + 25 Pola Bandar")
    print(Fore.GREEN + ">> Total: 50 Angka 2D")
    print(Fore.WHITE + ">> Author : Mamuju Cyber Team")
    print(Fore.RED + "====================================\n")

# --- Loading Effect ---
def loading_effect(text, duration=1.5):
    for _ in range(int(duration * 10)):
        for frame in ["|", "/", "-", "\\"]:
            sys.stdout.write(f"\r{Fore.CYAN}[{frame}] {text}")
            sys.stdout.flush()
            time.sleep(0.025)
    sys.stdout.write("\r" + " " * 40 + "\r")

# --- Hybrid PRNG Murni (25 Angka 2D) ---
def generate_prng_2d(numbers, count=25):
    results = []
    seed = int(time.time() * 1000) % 10000
    for _ in range(count):
        d1 = (seed + _) % 10
        d2 = (seed + _ * 2) % 10
        results.append(f"{d1}{d2}")
    return results

# --- Pola Setup Bandar (25 Angka 2D) ---
def generate_bandar_2d(numbers, count=25):
    results = []
    all_digits = [int(d) for n in numbers for d in str(n)]
    freq = Counter(all_digits)
    rare_digits = [d for d in range(10) if freq[d] == min(freq.values())]
    common_digits = [d for d, cnt in freq.most_common(3)]
    
    for i in range(count):
        # Pola 1: Bandar suka main di digit jarang + digit umum
        d1 = random.choice(rare_digits)
        d2 = random.choice(common_digits)
        results.append(f"{d1}{d2}")
    return results

# --- Main CLI Interface ---
def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    cyber_banner()

    print(Fore.CYAN + "Masukkan 5 angka 4D (pisahkan dengan spasi):")
    input_str = input(Fore.WHITE + ">> ").strip()

    numbers = list(map(int, input_str.split()))
    if len(numbers) != 5 or not all(100 <= num <= 9999 for num in numbers):
        print(Fore.RED + "Input tidak valid! Harus 5 angka 4D.")
        return

    print(Fore.GREEN + "\nAngka yang dimasukkan:")
    for num in numbers:
        print(Fore.YELLOW + f"> {num}")

    loading_effect("Menghasilkan 25 Angka 2D (PRNG Murni)...", 2)
    prng_results = generate_prng_2d(numbers)

    loading_effect("Menghasilkan 25 Angka 2D (Pola Bandar)...", 2)
    bandar_results = generate_bandar_2d(numbers)

    print(Fore.RED + "\n====================================")
    print(Fore.WHITE + Back.GREEN + Style.BRIGHT + "       HASIL 2D LENGKAP (50 ANGKA)       ")
    print(Fore.RED + "====================================")
    print(Fore.CYAN + "\n--- Hybrid PRNG Murni (25 Angka) ---")
    for i in range(0, 25, 5):
        print(Fore.CYAN + " | ".join(prng_results[i:i+5]))

    print(Fore.MAGENTA + "\n--- Pola Setup Bandar (25 Angka) ---")
    for i in range(0, 25, 5):
        print(Fore.MAGENTA + " | ".join(bandar_results[i:i+5]))

    print(Fore.RED + "====================================\n")

    print(Fore.CYAN + "Ingin generate lagi? (y/n)")
    choice = input(">> ").strip().lower()
    if choice == 'y':
        main()
    else:
        print(Fore.BLUE + "System shutdown initiated...")
        time.sleep(1)
        print(Fore.RED + "Terima kasih telah menggunakan 2D Generator Pro.")

if __name__ == "__main__":
    main()
