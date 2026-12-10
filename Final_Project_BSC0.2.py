import random
from datetime import datetime

now = datetime.now()

if now.hour == 7 and now.minute == 00:
    menu = {
        "burger": {
            "Vegi Double": 7.00,
            "Fry Potato Patty": 7.00,
            "Chef's Special Vegetarian": 7.00,
            "bread with cheese": 7.00,
        },
        "Drink": {
            "Coke": 7.00,
            "Wine": 7.00,
            "Sprite": 7.00,
            "'I HATE PEP*I!' poster": 7.00,
        },
        "burritoritos": {
            "Veg Burrito": 7.00,
            "Gravy Burrito": 7.00,
            "Saucy Burrito": 7.00,
            "Tortilla with cheese rolled": 7.00,
        },
        "sides": {
            "Spicy Fries": 7.00,
            "waffle Fries": 7.00,
            "Simple Fries": 7.00,
            "BIG Fries": 7.00,
            "BIG Spicy Fries": 7.00,
            "BIG Waffle Fries": 7.00,
            "Potato Nuggets": 7.00,
            "Apple Slices": 7.00,
            "Ranch": 7.00,
            "Garlic-Butter Ranch": 7.00,
            "Tomato Sauce": 7.00,
        },
    }
else:
    menu = {
        "burger": {
            "Vegi Double": 6.67,
            "Fry Potato Patty": 5.23,
            "Chef's Special Vegetarian": 8.99,
            "bread with cheese": 2.00,
        },
        "Drink": {
            "Coke": 1.00,
            "Wine": 10.00,
            "Sprite": 1.00,
            "'I HATE PEP*I!' poster": 5.00,
        },
        "burritoritos": {
            "Veg Burrito": 2.99,
            "Gravy Burrito": 2.99,
            "Saucy Burrito": 2.99,
            "Tortilla with cheese rolled": 1.99,
        },
        "sides": {
            "Spicy Fries": 1.99,
            "waffle Fries": 2.50,
            "Simple Fries": 1.99,
            "BIG Fries": 2.99,
            "BIG Spicy Fries": 2.99,
            "BIG Waffle Fries": 2.99,
            "Potato Nuggets": 2.99,
            "Apple Slices": 0.50,
            "Ranch": 0.69,
            "Garlic-Butter Ranch": 0.69,
            "Tomato Sauce": 0.69,
        },
    }

Items_inv = []
Guns_inv = []
Gun_prices = {"Pistol": 1500, "Shotgun": 5000, "AK-47": 15000}
Money = 0.0
Health = 100
Crime_stars = 0
University_degree = False
Loan_debt = 0.0


def reset_game():
    global Items_inv, Guns_inv, Money, Health, Crime_stars, University_degree, Loan_debt
    Items_inv = []
    Guns_inv = []
    Money = 0.0
    Health = 100
    Crime_stars = 0
    University_degree = False
    Loan_debt = 0.0


def display_menu():
    for category, items in menu.items():
        print(f"_-_{category.upper()}_-_")
        for item, price in items.items():
            print(f"  {item}: ${price}")


def get_valid_item(prompt_text, allowed_categories):
    while True:
        choice = input(prompt_text)
        for cat in allowed_categories:
            if choice in menu[cat]:
                return choice
        print("Try again wrong input")


def take_order():
    order = []
    order.append(get_valid_item("\nSelect A Drink: ", ["Drink"]))
    order.append(get_valid_item("\nSelect A Main Course (From burger and burrito menu): ", ["burger", "burritoritos"]))
    order.append(get_valid_item("\nSelect Your 1st Side Dish: ", ["sides"]))
    order.append(get_valid_item("\nSelect Your 2nd Side Dish: ", ["sides"]))
    while True:
        choice = input("\nWhat else do you want? (type 'done' to finish): ")
        if choice.lower() == "done":
            break
        found = False
        for items in menu.values():
            if choice in items:
                found = True
        if found:
            order.append(choice)
        else:
            print("Try again wrong input")
    return order


def confirm_and_pay(order):
    global Money, Health
    clean_order = ", ".join(order)
    confirmation = input(f"\nYour order: {clean_order}\n\nWould you like to continue type 1 for yes and 0 for no: ")

    if confirmation == "1":
        total = 0
        for choice in order:
            for items in menu.values():
                if choice in items:
                    total += items[choice]
        tax = 4 / 100 * total
        while True:
            try:
                tip = int(input("How much tip do you want to give!: "))
                break
            except ValueError:
                print("Invalid input! Please enter a whole number for the tip.")
        print(f"Tax is {tax:.2f}")
        print(f"Tip is {tip:.2f}")
        total_total = round(total + tax + tip, 2)
        print(f"Total: ${total_total:.2f}")
    elif confirmation == "0":
        order.clear()
        print("Order canceled. but you didn't have to do this you could have bought please just try again bro come'on you can do this please buy from us thats how we pay our rent")
        return
    else:
        print("Invalid Input order cancelled try again")
        return

    if Money < total_total:
        print("Gng u broke ngl")
        return

    payment_method = input("\n Cash or Card: ")

    if payment_method == "Cash":
        cash_machine = total_total
        money_inserted = total_total
        if cash_machine == money_inserted:
            print(f"ORDER PLACED!")
        if cash_machine >= total_total:
            print("Change Dropped!")
            Money = round(Money - total_total, 2)
            Health = min(100, Health + (len(order) * 8))
        else:
            print("Order failed")
    elif payment_method == "Card":
        print("Tap your card\n")
        print("Payment Succesful")
        Money = round(Money - total_total, 2)
        Health = min(100, Health + (len(order) * 8))
    else:
        print("Invalid input TRY ALL OVER AGAIN!")


def Main():
    global Money, Health, Crime_stars, Loan_debt
    while Money < 1000000 and Health > 0:
        if Loan_debt > 0:
            Loan_debt = round(Loan_debt * 1.03, 2)
        print(f"\nHealth: {Health}/100 | Crime Stars: {Crime_stars}/6 | Money: ${Money:.2f}/1,000,000 | Debt: ${Loan_debt:.2f}")
        print(f"Inventory: {Items_inv} | Guns: {Guns_inv}")

        if Crime_stars > 0:
            if random.random() < (0.35 + Crime_stars * 0.10):
                Police_encounter()
                if Health <= 0:
                    break

        if Money >= 1000000 and Loan_debt == 0:
            print("YOU WIN! You earned 1,000,000!")
            return
        elif Money >= 1000000 and Loan_debt > 0:
            print("Pay off your bank loan first before winning!")

        Path = input(
            "Choose one the path choose one with number you want so number 1 will do the option listed on their numbers\n"
            "1: Go to gun shop\n"
            "2: Go work at McDonald's\n"
            "3: Beg\n"
            "4: Go to university\n"
            "5: Go to bank\n"
            "6: STEAL BANK!\n"
            "7: Go to hospital\n"
            "8: Steal cars and sell\n"
            "9: Rob houses\n> "
        )

        if Path == "1":
            Gun_shop()
        elif Path == "2":
            Mcdonalds()
        elif Path == "3":
            Beg()
        elif Path == "4":
            University()
        elif Path == "5":
            Bank()
        elif Path == "6":
            Steal_bank()
        elif Path == "7":
            Hospital()
        elif Path == "8":
            Steal_cars()
        elif Path == "9":
            Rob_houses()
        else:
            print("Choose a valid path number")

    if Health <= 0:
        print("GAME OVER! You died.")
def Gun_shop():
    global Money, Guns_inv
    Answer = input(
        f'GUN STORE!; you have {Guns_inv}\n'
        'Sell Gun list number here:\n'
        'type "shop" for shop:\n'
        'type leave to leave:\n> '
    )

    if Answer == "shop":
        print(Gun_prices)
        Choice = input("Type gun name to buy: ")
        if Choice in Gun_prices:
            if Money >= Gun_prices[Choice] and len(Guns_inv) < 3:
                Money = round(Money - Gun_prices[Choice], 2)
                Guns_inv.append(Choice)
                print("Gun bought")
            else:
                print("Not enough money or gun slots full")
        else:
            print("Gun not found")
    elif Answer.isdigit() and 0 <= int(Answer) < len(Guns_inv):
        sold_gun = Guns_inv.pop(int(Answer))
        Money = round(Money + (Gun_prices[sold_gun] // 2), 2)
        print("Gun sold")
    elif Answer == "leave":
        return


def Mcdonalds():
    global Money
    Action = input("You are at McDonald's. Choose what to do\nGet job: 1\nEat here: 2\nLeave: 3\n> ")

    if Action == "1":
        print("*Playing McDonald's theme music...*")
        print("Flip the patties! Good patties = money, Bad patties = fired")
        flip = input("Type 'flip' when ready: ")
        if flip.lower() == "flip" and random.random() < 0.70:
            Money = round(Money + 120, 2)
            print("Good job! Earned money.")
        else:
            print("Bad patties! You got fired from McDonald's.")
    elif Action == "2":
        display_menu()
        customer_order = take_order()
        confirm_and_pay(customer_order)
    elif Action == "3":
        return


def Beg():
    global Money, Crime_stars
    print("give me money sir! Please money sir! SIR! SIRRR!")
    outcome = random.choices(["generous person", "angry cop", "nothing"], weights=[55, 25, 20])[0]
    if outcome == "generous person":
        Money = round(Money + random.randint(15, 45), 2)
        print("i am a woman but still you seem like a good man here is some moeny")
    elif outcome == "angry cop":
        Crime_stars = min(6, Crime_stars + 1)
        print("Crime star increased to 1 BEGGING NOT ALLOWED POLICE FOUND YOU!")
    else:
        print("lol no-one gave you anything apart from dust haha")


def University():
    global University_degree
    Action = input(
        "Welcome to University\n"
        "1: Take exam\n"
        "2: Go to Titan InfoTech (Requires Degree)\n"
        "3: Leave\n> "
    )

    if Action == "1":
        print("Answer the university questions:")
        a, b = random.randint(11, 25), random.randint(11, 19)
        ans = input(f"What is {a} x {b}? ")
        if ans.strip() == str(a * b):
            University_degree = True
            print("Good grades! You graduated! Titan InfoTech is now unlocked.")
        else:
            print("Bad grades! You failed.")
    elif Action == "2":
        if University_degree:
            Titan_InfoTech()
        else:
            print("You need good grades and a degree first!")
    elif Action == "3":
        return


def Titan_InfoTech():
    global Money, Health, University_degree
    Shift = input(
        "Welcome to Titan InfoTech\n"
        "1: Regular shift\n"
        "2: Overtime work\n"
        "3: Leave\n> "
    )

    if Shift == "1":
        if random.random() < 0.75:
            Money = round(Money + 18000, 2)
            print("Shift complete! You got paid.")
        else:
            University_degree = False
            print("You messed up the code and got fired!")
    elif Shift == "2":
        if random.random() < 0.80:
            Money = round(Money + 32000, 2)
            Health -= 20
            print("Overtime complete! Earned extra money, lost health.")
        else:
            Health -= 25
            University_degree = False
            print("You messed up the code and got fired!")
    elif Shift == "3":
        return


def Bank():
    global Money, Loan_debt
    Choice = input(
        "THE BANK! cha-ching\n"
        "1: Get loan\n"
        "2: Rob bank\n"
        "3: Pay loan\n"
        "4: Leave\n> "
    )

    if Choice == "1":
        if Loan_debt == 0:
            Money = round(Money + 15000, 2)
            Loan_debt = 18000.0
            print("Loan approved!")
        else:
            print("Pay off your current loan first.")

    elif Choice == "2":
        Steal_bank()
    elif Choice == "3":
        if Money >= Loan_debt:
            Money = round(Money - Loan_debt, 2)
            Loan_debt = 0.0
            print("Loan paid off!")
        else:
            print("bro is broke lol")
    elif Choice == "4":
        return


def Steal_bank():
    global Money, Crime_stars, Health
    if len(Guns_inv) > 0:
        print("You pull out your gun GIVE ME THE CASH!")
        win_chance = min(0.65, 0.30 + (len(Guns_inv) * 0.12))
        if random.random() < win_chance:
            Money = round(Money + random.randint(180000, 320000), 2)
            Crime_stars = min(6, Crime_stars + 4)
            print("Heist successful! Police are hunting you!")
        else:
            Crime_stars = min(6, Crime_stars + 5)
            Health -= 35
            print("Guards shot back! You escaped empty-handed.")
    else:
        print("You have no guns! The guards laughed, called you a loser and called the cops.")
        Crime_stars = min(6, Crime_stars + 2)


def Hospital():
    global Money, Health
    Choice = input("Welcome to the Hospital\n1: Heal to 100 Health (Costs Money)\n2: Leave\n> ")
    if Choice == "1":
        if Money >= 350:
            Money = round(Money - 350, 2)
            Health = 100
            print("Full Health!")
        else:
            print("Broke-er than ever FAHHH!")
    elif Choice == "2":
        return


def Steal_cars():
    global Money, Crime_stars
    print("You look for a car to hotwire...")
    wire = input("Pick a wire to cut (red/blue/yellow): ")
    if wire.lower() == random.choice(["red", "blue", "yellow"]):
        Money = round(Money + random.randint(6000, 18000), 2)
        Crime_stars = min(6, Crime_stars + 2)
        print("Car stolen and sold! Crime stars increased.")
    else:
        Crime_stars = min(6, Crime_stars + 1)
        print("Car alarm went off! Cops after are you.")


def Rob_houses():
    global Money, Crime_stars, Health, Items_inv
    print("You sneak into a neighborhood house...")
    if len(Items_inv) < 9:
        if random.random() < 0.55:
            loot = {"TV": 1500, "Jewelry": 4500, "Laptop": 2500, "Gold Watch": 6500, "Safe": 9000}
            item = random.choice(list(loot.keys()))
            Items_inv.append(item)
            Crime_stars = min(6, Crime_stars + 1)
            print("Stole an item! Sell it or keep it.")
            Sell_choice = input("Sell stolen items now? (yes/no): ")
            if Sell_choice.lower() == "yes":
                Money = round(Money + loot[item], 2)
                Items_inv.remove(item)
        else:
            Crime_stars = min(6, Crime_stars + 2)
            Health -= 15
            print("Homeowner chased you out while laughing at you for being the worst thief ever!")
    else:
        print("Your 9-slot inventory is full!")


def Police_encounter():
    global Crime_stars, Health
    print(f"POLICE ARE HUNTING YOU! Crime Stars: {Crime_stars}/6")
    Action = input("1: Shoot policemen\n2: Run away\n3: Surrender (Get busted)\n> ")
    if Action == "1":
        if len(Guns_inv) > 0:
            shoot_chance = min(0.75, 0.35 + (len(Guns_inv) * 0.15))
            if random.random() < shoot_chance:
                Crime_stars = min(6, Crime_stars + 1)
                Health -= 20
                print("You fought off the cops, but wanted level went up!")
            else:
                Health -= 45
                if Health > 0:
                    Jail()
        else:
            print("No guns to shoot with! You got busted.")
            Jail()
    elif Action == "2":
        run_chance = max(0.20, 0.70 - (Crime_stars * 0.08))
        if random.random() < run_chance:
            Crime_stars = max(0, Crime_stars - 1)
            print("You lost the cops for this turn.")
        else:
            print("Caught while running!")
            Jail()
    elif Action == "3":
        Jail()


def Jail():
    global Crime_stars, Guns_inv, Items_inv, Money, Health
    while Health > 0:
        print("YOU ARE BUSTED AND IN JAIL!")
        Crime_stars = 0
        Guns_inv.clear()
        Items_inv.clear()
        Action = input("1: Serve time (Lose money/turns)\n2: Escape jail\n> ")
        if Action == "1":
            Money = round(max(0.0, Money - 2500), 2)
            print("You paid bail/served time and returned home.")
            return
        elif Action == "2":
            code = input("Pick lock direction (left/right/up): ")
            if code.lower() == random.choice(["left", "right", "up"]):
                Crime_stars = 3
                print("JAILBREAK! You escaped, but cops are hunting you again!")
                return
            else:
                Health -= 20
                print("Escape failed! Guards beat you up and extended your sentence.")


while True:
    reset_game()
    Main()
    again = input("\nDo you want to play again? (yes/no): ")
    if again.lower() != "yes":
        break
