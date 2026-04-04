import random
import time
import threading
import msvcrt
import sys

# ---------- REFRESH TIMES ----------

REFRESH_TIME_NORMAL = 10
REFRESH_TIME_COMBO = 12
REFRESH_TIME_DEF_COMMON = 18
REFRESH_TIME_DEF_ALL = 22

REFRESH_TIME = REFRESH_TIME_NORMAL

paused = False
running = True
lock = threading.Lock()
MODE = 1

# ---------- DEFENSIVE CUE SETS ----------

COMMON_DEF_CUES = [
    "Slip(Dolje)", "Duck(Cucanj)", "Roll(L/R Cucanj)",
    "Parry(Take a hit)", "Block", "Pivot(Promjeni smjer)", "Step Back"
]

ALL_DEF_CUES = [
    "Slip", "Slip L", "Slip R",
    "Duck", "Bob", "Weave", "Bob & Weave",
    "Roll", "Roll Under", "Pull Back", "Lean Back",
    "Block", "High Guard", "Cover", "Shell",
    "Parry", "Catch", "Catch & Shoot", "Frame",
    "Step Back", "Step In", "Pivot", "Angle",
    "Side Step", "Slide Left", "Slide Right",
    "Circle Left", "Circle Right",
    "Clinch", "Tie Up", "Smother", "Push Off", "Inside Control",
    "Cut the Angle", "Get Off the Line", "Reset",
    "Hold Center", "Corner Out", "Back to Center",
    "Slip & Counter", "Roll & Fire",
    "Block & Counter", "Parry & Jab", "Catch & Cross"
]

# ---------- UI ----------

def print_header():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" + "="*40)
    print("      BOXING TRAINING GENERATOR")
    print("="*40)
    print(f"  MODE: {MODE} | REFRESH RATE: {REFRESH_TIME}s")
    print("-" * 40)
    print("  1 - NORMAL (Random Punches)")
    print("  2 - COMBO (Realistic Boxing)")
    print("  3 - COMBO + DEF (Common Coach Cues)")
    print("  4 - COMBO + DEF (ALL Tactical Cues)")
    print("-" * 40)
    print("\n")

# ---------- GENERATORS ----------

def generate_normal_combo():
    return [random.randint(1, 6) for _ in range(random.randint(3, 6))]

def generate_komb_combo():
    length = random.choices([2, 3, 4, 5], weights=[30, 30, 30, 10])[0]
    combo, backhand = [], 0

    for _ in range(length):
        punch = random.randint(1, 6)

        if punch in (2, 4, 6):
            backhand += 1
            if backhand > 2:
                punch = 1
        else:
            backhand = 0

        if punch in (5, 6) and random.random() < 0.6:
            punch = random.choice([1, 2, 3])

        combo.append(punch)

    return combo

def generate_def_cue():
    if MODE == 3:
        return random.choice(COMMON_DEF_CUES)
    if MODE == 4:
        return random.choice(ALL_DEF_CUES)
    return ""

# ---------- PRINT ----------

def print_combo():
    with lock:
        if not running:
            return

        if MODE == 1:
            combo = generate_normal_combo()
            print_block("PUNCH COMBINATION", combo)
            return

        if MODE == 2:
            combo = generate_komb_combo()
            print_block("BOXING COMBO", combo)
            return

        combo1 = generate_komb_combo()
        combo2 = generate_komb_combo()
        cue = generate_def_cue()

        line = f"{' - '.join(map(str, combo1))}  [ {cue} ]  {' - '.join(map(str, combo2))}"

        print("\n" + "-"*40)
        print(" > NEW COMBINATION:")
        print("  ", line)
        print("-"*40)
        print(" [ENTER] New | [SPACE] Pause | [T] Time | [C] Clear | [ESC] Stop")
        print("\n")

def print_block(title, combo):
    print("\n" + "-"*40)
    print(f" > {title}:")
    print("  ", " - ".join(map(str, combo)))
    print("-"*40)
    print(" [ENTER] New | [SPACE] Pause | [T] Time | [C] Clear | [ESC] Stop")
    print("\n")

# ---------- THREADS ----------

def timer_loop():
    global running
    while running:
        for _ in range(REFRESH_TIME):
            time.sleep(1)
            if not running:
                return
            if paused:
                break
        
        if running and not paused:
            print_combo()
        elif running and paused:
            time.sleep(0.5) # Anti-busy-wait

def keyboard_loop():
    global paused, running, REFRESH_TIME
    while running:
        if msvcrt.kbhit():
            key = msvcrt.getch()

            if key == b'\r' and not paused:
                print_combo()

            elif key == b' ':
                with lock:
                    paused = not paused
                    print(f"\n--- {'PAUSED' if paused else 'RESUMED'} ---")

            elif key.lower() == b't':
                with lock:
                    paused = True
                while True:
                    new_t = input("\n" + " "*10 + f"New time (s) [Earlier: {REFRESH_TIME}s]: ").strip()
                    if new_t.isdigit() and int(new_t) >= 3:
                        REFRESH_TIME = int(new_t)
                        break
                with lock:
                    paused = False

            elif key.lower() == b'c':
                print_header()
                print("\n(Screen Cleared)")

            elif key == b'\x1b':
                with lock:
                    running = False
                return

        time.sleep(0.05)

# ---------- MODE SELECTION ----------

def select_mode():
    print_header()

    while True:
        choice = input("Select mode (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            return int(choice)

# ---------- MAIN ----------

def main():
    global MODE, running, paused, REFRESH_TIME

    while True:
        MODE = select_mode()

        if MODE == 1:
            default_time = REFRESH_TIME_NORMAL
        elif MODE == 2:
            default_time = REFRESH_TIME_COMBO
        elif MODE == 3:
            default_time = REFRESH_TIME_DEF_COMMON
        elif MODE == 4:
            default_time = REFRESH_TIME_DEF_ALL

        # Flush keyboard buffer before asking for time
        import msvcrt
        while msvcrt.kbhit():
            msvcrt.getch()

        while True:
            time_choice = input(f"Enter refresh time (Optimal: {default_time}s): ").strip()
            if time_choice.isdigit():
                val = int(time_choice)
                if val >= 3:
                    REFRESH_TIME = val
                    break
            time.sleep(0.1) # Small delay to prevent terminal flood

        # Final flush before starting threads
        while msvcrt.kbhit():
            msvcrt.getch()

        running = True
        paused = False

        print_combo()

        t1 = threading.Thread(target=timer_loop)
        t2 = threading.Thread(target=keyboard_loop)

        t1.start()
        t2.start()

        t2.join()
        t1.join()

        answer = input("\nRestart? (Y/N): ").strip().upper()
        if answer != "Y":
            sys.exit()

# ---------- START ----------

if __name__ == "__main__":
    main()
