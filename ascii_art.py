#!/usr/bin/env python3
import sys
import time
import random
import os

# ANSI colors
RED     = "\033[31m"
GREEN   = "\033[32m"
YELLOW  = "\033[33m"
BLUE    = "\033[34m"
MAGENTA = "\033[35m"
CYAN    = "\033[36m"
WHITE   = "\033[37m"
BOLD    = "\033[1m"
RESET   = "\033[0m"

COLORS = [RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE]

# 5x7 bitmap font (each letter = 5 columns of 7 bits)
FONT = {
    'A': ["01110","10001","10001","11111","10001","10001","10001"],
    'B': ["11110","10001","10001","11110","10001","10001","11110"],
    'C': ["01111","10000","10000","10000","10000","10000","01111"],
    'D': ["11110","10001","10001","10001","10001","10001","11110"],
    'E': ["11111","10000","10000","11110","10000","10000","11111"],
    'F': ["11111","10000","10000","11110","10000","10000","10000"],
    'G': ["01111","10000","10000","10111","10001","10001","01111"],
    'H': ["10001","10001","10001","11111","10001","10001","10001"],
    'I': ["11111","00100","00100","00100","00100","00100","11111"],
    'J': ["00111","00010","00010","00010","10010","10010","01100"],
    'K': ["10001","10010","10100","11000","10100","10010","10001"],
    'L': ["10000","10000","10000","10000","10000","10000","11111"],
    'M': ["10001","11011","10101","10001","10001","10001","10001"],
    'N': ["10001","11001","10101","10011","10001","10001","10001"],
    'O': ["01110","10001","10001","10001","10001","10001","01110"],
    'P': ["11110","10001","10001","11110","10000","10000","10000"],
    'Q': ["01110","10001","10001","10001","10101","10010","01101"],
    'R': ["11110","10001","10001","11110","10100","10010","10001"],
    'S': ["01111","10000","10000","01110","00001","00001","11110"],
    'T': ["11111","00100","00100","00100","00100","00100","00100"],
    'U': ["10001","10001","10001","10001","10001","10001","01110"],
    'V': ["10001","10001","10001","10001","10001","01010","00100"],
    'W': ["10001","10001","10001","10101","10101","11011","10001"],
    'X': ["10001","10001","01010","00100","01010","10001","10001"],
    'Y': ["10001","10001","01010","00100","00100","00100","00100"],
    'Z': ["11111","00001","00010","00100","01000","10000","11111"],
    '0': ["01110","10001","10011","10101","11001","10001","01110"],
    '1': ["00100","01100","00100","00100","00100","00100","01110"],
    '2': ["01110","10001","00001","00010","00100","01000","11111"],
    '3': ["11111","00010","00100","00010","00001","10001","01110"],
    '4': ["00010","00110","01010","10010","11111","00010","00010"],
    '5': ["11111","10000","11110","00001","00001","10001","01110"],
    '6': ["00110","01000","10000","11110","10001","10001","01110"],
    '7': ["11111","00001","00010","00100","01000","01000","01000"],
    '8': ["01110","10001","10001","01110","10001","10001","01110"],
    '9': ["01110","10001","10001","01111","00001","00010","01100"],
    '!': ["00100","00100","00100","00100","00100","00000","00100"],
    '?': ["01110","10001","00001","00010","00100","00000","00100"],
    '.': ["00000","00000","00000","00000","00000","00000","00100"],
    ' ': ["00000","00000","00000","00000","00000","00000","00000"],
}

def render_text(text, char='#', color=None):
    text = text.upper()
    rows = [""] * 7
    for i, letter in enumerate(text):
        glyph = FONT.get(letter, FONT[' '])
        for r in range(7):
            rows[r] += glyph[r].replace('1', char).replace('0', ' ')
            if i < len(text) - 1:
                rows[r] += " "
    return rows

def print_colored(rows, color):
    for row in rows:
        if color:
            print(color + row + RESET)
        else:
            print(row)

def style_block(text):
    rows = render_text(text, '#')
    print_colored(rows, BOLD + WHITE)

def style_rainbow(text):
    rows = render_text(text, '█')
    for i, row in enumerate(rows):
        colored = ""
        for j, ch in enumerate(row):
            if ch != ' ':
                colored += COLORS[(i + j) % len(COLORS)] + ch + RESET
            else:
                colored += ch
        print(colored)

def style_matrix(text):
    rows = render_text(text, '0')
    chars = list("01")
    for row in rows:
        colored = ""
        for ch in row:
            if ch != ' ':
                colored += GREEN + random.choice(chars) + RESET
            else:
                colored += ch
        print(colored)

def style_fire(text):
    fire_chars = ['░', '▒', '▓', '█']
    rows = render_text(text, '█')
    fire_colors = [RED, RED, YELLOW, YELLOW, WHITE]
    for i, row in enumerate(rows):
        colored = ""
        c = fire_colors[min(i, len(fire_colors)-1)]
        fc = fire_chars[min(i // 2, len(fire_chars)-1)]
        for ch in row:
            if ch != ' ':
                colored += c + fc + RESET
            else:
                colored += ch
        print(colored)

def style_neon(text):
    rows = render_text(text, '▓')
    for i, row in enumerate(rows):
        color = CYAN if i % 2 == 0 else MAGENTA
        print(color + BOLD + row + RESET)

def animate_wave(text):
    rows = render_text(text, '█')
    width = max(len(r) for r in rows)
    print(f"\n{CYAN}~ Vague animée (Ctrl+C pour arrêter) ~{RESET}\n")
    try:
        t = 0
        while True:
            output = ""
            for i, row in enumerate(rows):
                offset = int(2 * (1 + __import__('math').sin((t + i) * 0.5)))
                color = COLORS[(t + i) % len(COLORS)]
                output += color + " " * offset + row + RESET + "\n"
            sys.stdout.write("\033[{}A".format(len(rows)))
            sys.stdout.write(output)
            sys.stdout.flush()
            time.sleep(0.1)
            t += 1
    except KeyboardInterrupt:
        print()

STYLES = {
    "1": ("Block classique",  style_block),
    "2": ("Arc-en-ciel",      style_rainbow),
    "3": ("Matrix",           style_matrix),
    "4": ("Feu",              style_fire),
    "5": ("Néon",             style_neon),
    "6": ("Vague animée",     lambda t: animate_wave(t)),
}

def menu():
    os.system('clear')
    print(BOLD + CYAN)
    print("╔══════════════════════════════════╗")
    print("║     ASCII ART GENERATOR  v1.0    ║")
    print("╚══════════════════════════════════╝")
    print(RESET)

    while True:
        text = input(f"{YELLOW}Entrez votre texte (max ~8 chars pour un beau rendu){RESET} : ").strip()
        if not text:
            continue
        if len(text) > 12:
            print(f"{RED}Texte trop long, il sera tronqué à 12 caractères.{RESET}")
            text = text[:12]

        print(f"\n{BOLD}Choisissez un style :{RESET}")
        for key, (name, _) in STYLES.items():
            print(f"  {CYAN}{key}{RESET}. {name}")

        choice = input(f"\n{YELLOW}Style [1-6]{RESET} : ").strip()
        if choice not in STYLES:
            print(f"{RED}Choix invalide.{RESET}\n")
            continue

        name, fn = STYLES[choice]
        print(f"\n{BOLD}── {name} ──{RESET}\n")
        fn(text)
        print()

        again = input(f"{YELLOW}Encore ? [o/n]{RESET} : ").strip().lower()
        if again != 'o':
            print(f"\n{MAGENTA}À bientôt !{RESET}\n")
            break

if __name__ == "__main__":
    menu()
