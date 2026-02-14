import random
import time

def generate_ticket():
    ticket = set(random.sample(range(1, 80), 25))
    print("\nYour Ticket:")
    print(ticket)
    return ticket

def play_game(ticket):
    numbers = list(range(1, 80))
    random.shuffle(numbers)

    matched = set()

    print("\nGame Started!")
    print("Press ENTER to get the next number...\n")

    for num in numbers:
        input("Press Enter to continue...")
        print("System called:", num)

        if num in ticket:
            matched.add(num)
            print("🎯 Matched!", num)
        else:
            print("❌ Not on your ticket")

        print("Total Matches:", len(matched))
        print("Matched Numbers:", matched)
        print("-" * 30)

        if len(matched) == 5:
            print("\n🎉 CONGRATULATIONS! YOU WON 🎉")
            print("You matched 5 numbers first!")
            return

    print("\nGame Over! No more numbers.")

def main():
    print("🎲 Welcome to Tambola Match Game 🎲")
    ticket = generate_ticket()
    play_game(ticket)

# Start the game
main()
