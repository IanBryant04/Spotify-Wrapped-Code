import os
import sys
import time

DATA_PATH = r"C:\Users\ballo\OneDrive\Desktop\Code\Other\LastFM\ianbryant123-Scrobbles.csv"


def main():
    menu_actions = {
        "1": run_listening_time,
        "2": run_top_songs,
        "3": run_top_artists,
        "4": run_top_albums,
        "5": run_all,
        "0": exit_program,}
    
    while True:
        clear_screen() #clears after run
        print_header()
        print_menu()
        
        choice = input(f"    {Colors.GREEN}>{Colors.RESET}  Enter your choice: {Colors.GREEN}").strip()
        print(Colors.RESET, end="")
        
        if choice in menu_actions:
            menu_actions[choice]()
        else:
            print(f"\n    {Colors.RED}[!] Invalid option. Please try again.{Colors.RESET}")
            time.sleep(1.5)




class Colors:
    GREEN = '\033[38;5;46m'      # Spotify green
    DARK_GREEN = '\033[38;5;34m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    DARK_GRAY = '\033[38;5;240m'
    CYAN = '\033[96m'
    YELLOW = '\033[93m'
    MAGENTA = '\033[95m'
    RED = '\033[91m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')



LOGO = f"""
            {Colors.GREEN}                 ╔═╗╔═╗╔═╗╔╦╗╦╔═╗╦ ╦
            {Colors.GREEN}                 ╚═╗╠═╝║ ║ ║ ║╠╣ ╚╦╝
            {Colors.GREEN}                 ╚═╝╩  ╚═╝ ╩ ╩╚   ╩
            {Colors.WHITE}                   ╔═╗╔╦╗╔═╗╔╦╗╔═╗
            {Colors.WHITE}                   ╚═╗ ║ ╠═╣ ║ ╚═╗
            {Colors.WHITE}                   ╚═╝ ╩ ╩ ╩ ╩ ╚═╝{Colors.RESET}
            """

def print_header():
    print(f"\n{Colors.DARK_GRAY}    {'━' * 50}{Colors.RESET}")
    print(LOGO)
    print(f"{Colors.GRAY}            ~ Your Personal Listening Analytics ~{Colors.RESET}")
    print(f"\n{Colors.DARK_GRAY}    {'━' * 50}{Colors.RESET}\n")

def print_menu():
    menu_items = [
        ("1", "Listening Time", "Total hours & listening patterns"),
        ("2", "Top Songs", "Your most played tracks"),
        ("3", "Top Artists", "Artists you listen to most"),
        ("4", "Top Albums", "Your favorite albums"),
        ("5", "Run All Analytics", "Complete listening report"),
        ("0", "Exit", "Close the application"),]
    
    print(f"    {Colors.WHITE}{Colors.BOLD}SELECT AN OPTION:{Colors.RESET}\n")
    
    for key, title, desc in menu_items:
        if key == "5":
            print(f"    {Colors.DARK_GRAY}{'─' * 46}{Colors.RESET}")
        print(f"    {Colors.GREEN}[{key}]{Colors.RESET}  {Colors.WHITE}{title}{Colors.RESET}")
        print(f"         {Colors.GRAY}{desc}{Colors.RESET}\n")

def print_divider(char="─", length=50):
    print(f"\n    {Colors.DARK_GRAY}{char * length}{Colors.RESET}\n")

def loading_animation(text="Loading", duration=1.5):
    frames = ["*", "**", "***", "**", "*"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        print(f"\r    {Colors.GREEN}{frames[i % len(frames)]:3} {text}...{Colors.RESET}", end="", flush=True)
        time.sleep(0.2)
        i += 1
    print(f"\r    {Colors.GREEN}[OK] {text} complete!{Colors.RESET}    ")

def section_header(title):
    print(f"\n    {Colors.GREEN}{'=' * 50}{Colors.RESET}")
    print(f"    {Colors.WHITE}{Colors.BOLD}{title.upper()}{Colors.RESET}")
    print(f"    {Colors.GREEN}{'=' * 50}{Colors.RESET}\n")


#MENU FUNCTIONS
def run_listening_time():
    section_header("Listening Time Analysis")
    loading_animation("Calculating listening time")
    from ListeningTime import Execute_LT
    Execute_LT(DATA_PATH)
    input(f"\n    {Colors.GRAY}Press Enter to return to menu...{Colors.RESET}")

def run_top_songs():
    section_header("Top Songs")
    loading_animation("Analyzing your top tracks")
    from TopSongs import Execute_TS
    Execute_TS(DATA_PATH)
    input(f"\n    {Colors.GRAY}Press Enter to return to menu...{Colors.RESET}")

def run_top_artists():
    section_header("Top Artists")
    loading_animation("Finding your favorite artists")
    from TopArtists import Execute_TART
    Execute_TART(DATA_PATH)
    input(f"\n    {Colors.GRAY}Press Enter to return to menu...{Colors.RESET}")

def run_top_albums():
    section_header("Top Albums")
    loading_animation("Discovering your top albums")
    from TopAlbums import Execute_TA
    Execute_TA(DATA_PATH)
    input(f"\n    {Colors.GRAY}Press Enter to return to menu...{Colors.RESET}")

def run_all():
    section_header("Complete Listening Report")
    
    print(f"    {Colors.CYAN}Running all analytics...{Colors.RESET}\n")
    
    loading_animation("Calculating listening time")
    from ListeningTime import Execute_LT
    Execute_LT(DATA_PATH)
    print_divider()
    
    loading_animation("Analyzing top songs")
    from TopSongs import Execute_TS
    Execute_TS(DATA_PATH)
    print_divider()
    
    loading_animation("Finding top artists")
    from TopArtists import Execute_TART
    Execute_TART(DATA_PATH)
    print_divider()
    
    loading_animation("Discovering top albums")
    from TopAlbums import Execute_TA
    Execute_TA(DATA_PATH)
    
    print(f"\n    {Colors.GREEN}{'=' * 50}")
    print(f"    {Colors.WHITE}All analytics complete!{Colors.RESET}")
    print(f"    {Colors.GREEN}{'=' * 50}{Colors.RESET}")
    
    input(f"\n    {Colors.GRAY}Press Enter to return to menu...{Colors.RESET}")

def exit_program():
    clear_screen()
    sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        exit_program()