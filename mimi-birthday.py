
import random
import sys
import time

# ==========================================
# MIMI'S MAGICAL BIRTHDAY
# A little universe made with Python ♡
# ==========================================

PINK = "\033[38;5;213m"
PURPLE = "\033[38;5;141m"
BLUE = "\033[38;5;117m"
WHITE = "\033[38;5;255m"
GOLD = "\033[38;5;220m"
RESET = "\033[0m"
BOLD = "\033[1m"

def clear():
    print("\033[2J\033[H", end="", flush=True)

def wait(message="Press ENTER to continue"):
    print()
    input(BLUE + message + " ♡ " + RESET)

def type_text(text, color=PINK, delay=0.045):
    print(color, end="", flush=True)
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(RESET)

def center(text):
    print(text.center(65))

def sparkle(count=15):
    symbols = ["✦", "✧", "⋆", "·", "˚"]
    colors = [PINK, PURPLE, BLUE, GOLD, WHITE]

    for _ in range(count):
        line = " " * random.randint(0, 35)
        line += random.choice(colors)
        line += random.choice(symbols)
        print(line + RESET)
        time.sleep(0.07)

# ==========================================
# 01 — THE UNIVERSE
# ==========================================

def opening():
    clear()

    center(PURPLE + "✦       ⋆       ✧       ⋆       ✦" + RESET)
    print()

    for line in [
        "       A LITTLE MAGIC FOR YOU",
        "",
        "              M I M I",
        "",
        "       MADE WITH LOVE & CODE",
    ]:
        center(PINK + BOLD + line + RESET)
        time.sleep(0.5)

    print()
    sparkle(20)
    wait("Press ENTER to enter your universe")

# ==========================================
# 02 — THE ARROW
# ==========================================

def arrow_scene():
    clear()
    center(PURPLE + "SOME MAGIC IS ON ITS WAY..." + RESET)
    print()

    for step in range(10):
        clear()
        print()
        center(BLUE + "       ✦             ⋆             ✧" + RESET)
        print()

        print(" " * (step * 3) + PINK + "  /" + RESET)
        print(" " * (step * 3) + GOLD + " /------->" + RESET)
        print(" " * (step * 3) + PURPLE + " /" + RESET)

        time.sleep(0.13)

    clear()
    center(GOLD + "✧       ✦       ✧       ✦       ✧" + RESET)
    center(PINK + "♡  ♡  ♡  ♡  ♡  ♡  ♡" + RESET)
    sparkle(20)
    wait()

# ==========================================
# 03 — HEART BURST
# ==========================================

def heart_burst():
    clear()

    hearts = [
        "       ♡          ♥          ♡",
        "   ♥        ♡          ♥",
        "         ♡       ♥",
        "   ♡           ♥          ♡",
        "        ♥           ♡",
    ]

    for _ in range(3):
        for line in hearts:
            center(random.choice([PINK, PURPLE, BLUE]) + line + RESET)
            time.sleep(0.15)

    wait()

# ==========================================
# 04 — THE CAKE
# ==========================================

def cake_scene():
    clear()
    center(PURPLE + "A BIRTHDAY SURPRISE..." + RESET)
    time.sleep(1)

    layers = [
        [
            "             .--------.",
            "             |  ♡ ♡  |",
            "             '--------'",
        ],
        [
            "          .--------------.",
            "          |  ✧  ♡  ✧   |",
            "          '--------------'",
        ],
        [
            "       .--------------------.",
            "       |  ♡  ✧  ♡  ✧  ♡  |",
            "       '--------------------'",
        ],
    ]

    for layer in layers:
        print()
        for line in layer:
            center(PINK + line + RESET)
            time.sleep(0.3)
        time.sleep(0.6)

    print()
    center(GOLD + "          i   i   i   i   i" + RESET)
    center(GOLD + "         (^) (^) (^) (^) (^)" + RESET)
    center(PURPLE + "       .----------------------." + RESET)
    center(PINK + "       |    A CAKE FOR MIMI   |" + RESET)
    center(PURPLE + "       '----------------------'" + RESET)

    wait("Touch ENTER to blow out the candles")

    clear()
    center(BLUE + "          .   .   .   .   ." + RESET)
    center(WHITE + "             candles out!" + RESET)
    center(PINK + "          ♡   ♡   ♡   ♡" + RESET)
    time.sleep(1.5)

    clear()
    center(GOLD + "✦ HAPPY BIRTHDAY MIMI ✦" + RESET)
    center(PINK + "♡       ♡       ♡       ♡" + RESET)
    sparkle(12)
    wait()

# ==========================================
# 05 — CONNECT THE STARS
# ==========================================

def star_game():
    clear()
    center(PURPLE + "A LITTLE GAME FOR YOU" + RESET)
    print()
    center(BLUE + "Connect the stars in the right order." + RESET)
    print()

    positions = [
        "       1 ✦",
        "                         2 ✦",
        "                  3 ✧",
        "                         4 ✦",
        "       5 ✧",
        "                  6 ✦",
    ]

    for point in positions:
        center(GOLD + point + RESET)
        time.sleep(0.4)

    print()
    type_text("Let's connect the stars...", BLUE)

    for number in range(1, 7):
        input(PINK + f"Connect star {number} — press ENTER " + RESET)
        center(PURPLE + "             ✧━━━━━━✧" + RESET)
        time.sleep(0.2)

    clear()

    heart = [
        "          ♥♥       ♥♥",
        "        ♥♥♥♥♥   ♥♥♥♥♥",
        "       ♥♥♥♥♥♥♥ ♥♥♥♥♥♥♥",
        "        ♥♥♥♥♥♥♥♥♥♥♥",
        "          ♥♥♥♥♥♥♥",
        "            ♥♥♥",
        "              ♥",
    ]

    for line in heart:
        center(PINK + line + RESET)
        time.sleep(0.2)

    print()
    center(GOLD + "YOU MADE A HEART!" + RESET)
    wait()

# ==========================================
# 06 — THE LITTLE OWL
# ==========================================

def owl_scene():
    clear()
    center(BLUE + "A LITTLE VISITOR IS COMING..." + RESET)
    time.sleep(1)

    for step in range(8):
        clear()
        print("\n\n")
        print(" " * (step * 3) + GOLD + "  ,_,")
        print(" " * (step * 3) + GOLD + " (O,O)")
        print(" " * (step * 3) + GOLD + " (   )")
        print(" " * (step * 3) + GOLD + "  -\"-\"" + RESET)
        print()
        center(PURPLE + "✦      ⋆       ✧       ✦" + RESET)
        time.sleep(0.2)

    clear()
    center(GOLD + "          ,_,")
    center(GOLD + "         (O,O)")
    center(GOLD + "         (   )")
    center(GOLD + "          -\"-\"" + RESET)
    print()
    center(PINK + "          [ ✉ ]" + RESET)
    center(BLUE + "       A LETTER FOR YOU ♡" + RESET)

    wait("Press ENTER to open the envelope")

# ==========================================
# 07 — THE SECRET MESSAGE
# ==========================================

def final_message():
    clear()

    center(PURPLE + "╭──────────────────────────────╮")
    center("│         FOR MIMI             │")
    center("╰──────────────────────────────╯" + RESET)
    print()

    # CHANGE THIS MESSAGE LATER
    message = [
        "Dear Mimi,",
        "",
        "I hope your days are filled",
        "with little moments of magic.",
        "",
        "You deserve all the happiness",
        "in this universe.",
        "",
        "Happy Birthday ♡",
    ]

    for line in message:
        center(PINK + line + RESET)
        time.sleep(0.6)

    print()
    sparkle(20)
    center(GOLD + BOLD + "KEEP SHINING, MIMI ♡" + RESET)
    print()
    center(BLUE + "Made with love, just for you." + RESET)

# ==========================================
# THE MAIN STORY
# ==========================================

def main():
    try:
        opening()
        arrow_scene()
        heart_burst()
        cake_scene()
        star_game()
        owl_scene()
        final_message()

    except KeyboardInterrupt:
        clear()
        center(PINK + "The magic will be here whenever you return ♡" + RESET)

    finally:
        print(RESET)

if __name__ == "__main__":
    main()
