import os

def clear():
    """Clear the terminal screen on Windows, Linux, or macOS."""
    os.system("cls" if os.name == "nt" else "clear")

def hello_menu():
    """Demonstrate the print() function."""
    while True:
        clear()
        print("=" * 50)
        print("   A1. HELLO WORLD!!! ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Print your own greeting")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            print("Hello, World!")
        elif choice == "2":
            msg = input("Your greeting ---> ")
            print(msg)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def datatypes_menu():
    """Show the four basic Python data types."""
    while True:
        clear()
        print("=" * 50)
        print("   A2. DATA TYPES ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Show type of any value that you enter")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            name = "Rey Justine Magsino"
            is_cute = True
            weight = 50
            height = 171.45
            print(f"String:  {name}")
            print(f"Boolean: {is_cute}")
            print(f"Integer: {weight}")
            print(f"Float:   {height}")
        elif choice == "2":
            print("Always use a double quotation mark for strings, no quotes for numbers, and True/False for booleans.")
            try:
                val = eval(input("Enter a value: "))
                print(f"{val!r} -> {type(val).__name__}")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def escape_menu():
    """Demonstrate escape sequences like \\n, \\t, \\r, \\\\, \\\", \\b."""
    while True:
        clear()
        print("=" * 50)
        print("   A3. ESCAPE SEQUENCES ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Show escape sequence")
        print("3. Try your own with escape sequences")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            motto = ("The Quick \rBrown Fox Jumps\t\t\t over the Lazy Dog. A \n"
                     "everything \b\b\b\b\b happens \\for a\" reason")
            print(motto)
        elif choice == "2":
            print(r"\n  = new line")
            print(r"\t  = tab")
            print(r"\r  = carriage return")
            print(r"\\  = backslash")
            print(r"\"  = double quote")
            print(r"\b  = backspace")
        elif choice == "3":
            seq = input("Enter a sentence with escape sequence: ")
            seq = (seq.replace("\\n", "\n")
                    .replace("\\t", "\t")
                    .replace("\\r", "\r")
                    .replace("\\b", "\b")
                    .replace("\\\\", "\\")
                    .replace('\\"', '"'))
            print(seq)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def eval_type_menu():
    """Demonstrate eval() and type() together."""
    while True:
        clear()
        print("=" * 50)
        print("   A4. eval() & type() ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Add 5 to your own number")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                x = eval(input("Enter a number --> "))
                total = x + 5
                print(f"type(x) = {type(x)}")
                print(f"x + 5 = {total}")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == "2":
            try:
                x = eval(input("Enter a number: "))
                print(f"{x} + 5 = {x + 5}")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def strings_menu():
    """Build a sentence using += string concatenation."""
    while True:
        clear()
        print("=" * 50)
        print("   A5. STRING CONCATENATION ")
        print("=" * 50)
        print("1. Demo")
        print("2. Interactive")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            hobbies = ""
            for h in ("reading", "watching anime", "gaming"):
                hobbies += h + ", "
            print(f"So, my hobbies are {hobbies[:-2]}.")
        elif choice == "2":
            hobbies = ""
            h = input("What are your hobbies --> "); hobbies += h + ", "
            h = input("What else --> ");              hobbies += h + ", "
            h = input("What else --> ");              hobbies += h + "."
            print(f"So, my hobbies are {hobbies}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def ascii_art_menu():
    """Print name inside a star banner."""
    while True:
        clear()
        print("=" * 50)
        print("   A6. ASCII ART ")
        print("=" * 50)
        print("1. Show star name banner")
        print("2. Box with your own name")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            print("\t\t\t\t\t\t\t\t\t\t\t\t\t*")
            print("\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*")
            print("\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*")
            print("\t\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t*")
            print('\t\t\t\t\t\t\t\t\t*\t\t\tHi! My name is\t\t\t\t*')
            print('\t\t\t\t\t\t\t\t\t\t*\t\\"REY JUSTINE MAGSINO"\\\t\t*')
            print("\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*")
            print("\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*")
            print("\t\t\t\t\t\t\t\t\t\t\t\t\t*")
        elif choice == "2":
            name = input("Enter your name: ")
            width = len(name) + 4
            print("+" + "-" * width + "+")
            print("|  " + name + "  |")
            print("+" + "-" * width + "+")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue...")

def arithmetic_menu():
    """Arithmetic operators on two numbers."""
    while True:
        clear()
        print("=" * 50)
        print("   B1. ARITHMETIC OPERATORS")
        print("=" * 50)
        print("1. Run the code")
        print("2. Custom two numbers")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            a, b = 23, 4
        elif choice == "2":
            try:
                a = float(input("First ---> "))
                b = float(input("Second ---> "))
            except ValueError:
                print("Please enter numbers.")
                input("\nPress Enter to continue")
                continue
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
            input("\nPress Enter to continue")
            continue

        print(f"{a} + {b} = {a + b}")
        print(f"{a} - {b} = {a - b}")
        print(f"{a} * {b} = {a * b}")
        print(f"{a} / {b} = {a / b}")
        try:
            power = a ** b
        except OverflowError:
            power = "result too large to display"
        print(f"{a} ** {b} = {power}")
        print(f"{a} // {b} = {a // b}")
        print(f"{a} % {b} = {a % b}")
        input("\nPress Enter to continue")


def assignment_menu():
    """Compound assignment operators (+=, -=, *=, /=)."""
    while True:
        clear()
        print("=" * 50)
        print("   B2. COMPOUND ASSIGNMENT")
        print("=" * 50)
        print("1. Run the code")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            total = 0
            print(f"Start: total = {total}")
            for op in ["+", "+", "+", "+", "-", "-", "*", "*", "/", "/"]:
                try:
                    n = float(input(f"total {op}= ? : "))
                except ValueError:
                    print("Skipping invalid input.")
                    continue
                if op == "+":   total += n
                elif op == "-": total -= n
                elif op == "*": total *= n
                elif op == "/":
                    if n == 0:
                        print("Cannot divide by zero.")
                        continue
                    total /= n
                print(f"  total = {total}")
            print(f"Final total: {total}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def relational_menu():
    """ Relational operators (>, <, >=, <=, ==, !=)."""
    while True:
        clear()
        print("=" * 50)
        print("   B3. RELATIONAL OPERATORS ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Compare your own")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            x, y = 12, 21
            t1, t2 = "Juhoon", "James"
            print(f"{x} > {y} = {x > y}")
            print(f"{x} < {y} = {x < y}")
            print(f"{x} >= {y} = {x >= y}")
            print(f"{x} <= {y} = {x <= y}")
            print(f"{x} == {y} = {x == y}")
            print(f"{t1} == {t2} = {t1 == t2}")
            print(f"{x} != {y} = {x != y}")
            print(f"{t1} != {t2} = {t1 != t2}")
        elif choice == "2":
            try:
                a = int(input("First ---> "))
                b = int(input("Second ---> "))
                print(f"{a} > {b}  = {a > b}")
                print(f"{a} < {b}  = {a < b}")
                print(f"{a} == {b} = {a == b}")
                print(f"{a} != {b} = {a != b}")
            except ValueError:
                print("Please enter integers.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def logical_menu():
    """ Logical operators (and, or, not)."""
    while True:
        clear()
        print("=" * 50)
        print("   B4. LOGICAL OPERATORS")
        print("=" * 50)
        print("1. Run the code")
        print("2. Truth table")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            a, b, c = 4, 30, 23
            print(f"a > b or c < a = {a > b or c < a}")
            print(f"a > b or c < a and c == b = {a > b or c < a and c == b}")
            print(f"c < a and c == b = {c < a and c == b}")
            print(f"not(c < a and c == b) = {not(c < a and c == b)}")
        elif choice == "2":
            for t in (True, False):
                for f in (True, False):
                    print(f"{t} and {f} = {t and f} | {t} or {f} = {t or f} | not {t} = {not t}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def money_menu():
    """Break an amount into PHP denominations using // and %."""
    while True:
        clear()
        print("=" * 50)
        print("   B5. MONEY BREAKDOWN ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Custom amount")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                money = int(input("Enter money deposited ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
        elif choice == "2":
            try:
                money = int(input("Enter amount ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
            input("\nPress Enter to continue")
            continue

        print("=" * 40)
        print(f"Money deposited ---> {money}")
        remaining = money
        for d in [1000, 500, 200, 100, 50, 20, 10, 5, 1]:
            count = remaining // d
            remaining = remaining % d
            print(f"{d:>5} = {count}")
        print("=" * 40)
        input("\nPress Enter to continue")

def if_else_menu():
    """ Simple if/else (login and even/odd)."""
    while True:
        clear()
        print("=" * 50)
        print("   C1. IF / ELSE ")
        print("=" * 50)
        print("1. Login demo")
        print("2. Even or odd")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            username, password = "reyyy", "123456789"
            u = input("Input username --> ")
            p = input("Input password --> ")
            print("ACCESS GRANTED" if u == username and p == password else "ACCESS DENIED")
        elif choice == "2":
            try:
                n = int(input("Enter a number: "))
                print(f"{n} is {'EVEN' if n % 2 == 0 else 'ODD'}")
            except ValueError:
                print("Please enter an integer.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def getpass_menu():
    """ if/else with getpass (hidden password input)."""
    while True:
        clear()
        print("=" * 50)
        print("   C2. IF/ELSE + getpass ")
        print("=" * 50)
        print("1. Run the code")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                import getpass
                pw_input = getpass.getpass
            except ImportError:
                print("getpass unavailable; falling back to input().")
                pw_input = input
            username, password = "reyyy", "123456789"
            try:
                u = pw_input("Input username --> ")
            except Exception:
                u = input("Input username --> ")
            p = input("Input password --> ")
            print("ACCESS GRANTED" if u == username and p == password else "ACCESS DENIED")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def if_elif_menu():
    """ if/elif/else chain (age bracket classifier)."""
    while True:
        clear()
        print("=" * 50)
        print("   C3. IF / ELIF / ELSE ")
        print("=" * 50)
        print("1. Age bracket classifier")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                age = int(input("Age --> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            if 1 <= age <= 5:       print("INFANT")
            elif 6 <= age <= 12:    print("KID")
            elif 13 <= age <= 19:   print("TEENAGER")
            elif 20 <= age <= 29:   print("EARLY ADULT")
            elif 30 <= age <= 45:   print("ADULT")
            elif 46 <= age <= 59:   print("LATE ADULT")
            elif 60 <= age <= 150:  print("SENIOR")
            elif age >= 151:        print("IMMORTAL")
            else:                   print("INVALID")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def nested_menu():
    """ Nested conditionals in real-world logic."""
    while True:
        clear()
        print("=" * 50)
        print("   C4. NESTED CONDITIONALS")
        print("=" * 50)
        print("1. Loan interest ")
        print("2. Shipping fee ")
        print("3. Business loan reviewer ")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                age = int(input("Age ---> "))
                employed = input("Employed? (Yes/No) --> ").strip().lower() == "y"
                credit = int(input("Credit score ---> "))
                income = float(input("Annual income ---> "))
                collateral = input("Collateral? (Yes/No) --> ").strip().lower() == "y"
            except ValueError:
                print("Invalid input.")
                input("\nPress Enter to continue")
                continue
            if 21 <= age < 60 and employed:
                print("You pass the baseline criteria")
                if credit >= 750:
                    print("High credit + high salary. Interest = 4.5" if income >= 100000
                          else "High credit + okay salary. Interest = 5.0")
                elif 600 <= credit < 750:
                    if collateral:
                        print("Fair credit + collateral. Interest = 7.0")
                    elif income < 40000:
                        print("Fair credit, no collateral, low income. Interest = 9.5")
                else:
                    print("Rejected: Credit score too low")
            else:
                print("Rejected: Fails baseline criteria")

        elif choice == "2":
            try:
                name = input("Sender name ---> ")
                item = input("Order ---> ")
                fragile = input("Fragile? (Yes/No) --> ").strip().lower() == "yes"
                weight = float(input("Weight (kg) ---> "))
                distance = float(input("Distance (km) ---> "))
                express = input("Express? (Yes/No) --> ").strip().lower() == "yes"
                intl = input("International? (Yes/No) --> ").strip().lower() == "yes"
            except ValueError:
                print("Invalid input.")
                input("\nPress Enter to continue")
                continue
            base = (weight * 2.5) + (distance * 0.15)
            if distance <= 100 and weight <= 2 and not express and not intl:
                total = 0
            elif intl and express:
                total = (base * 1.4) + 50
            elif weight > 20 and intl or express:
                total = (base * 1.2) + 25
            elif distance > 1000 or weight > 30:
                total = base + 30
            else:
                total = base
            shipping = total - base
            print(f"Sender: {name} | Order: {item}")
            print(f"Fragile: {fragile} | Weight: {weight}kg | Distance: {distance}km")
            print(f"Express: {express} | International: {intl}")
            print(f"Base: PHP {base:.2f} | Shipping: PHP {shipping:.2f} | Total: PHP {total:.2f}")

        elif choice == "3":
            try:
                age = int(input("Owner age ---> "))
                revenue = float(input("Monthly revenue ---> "))
                credit = int(input("Credit score ---> "))
                years = float(input("Years in business ---> "))
                defaults = input("Bankruptcy? (Yes/No) --> ").strip().lower() == "y"
                collateral_name = input("Collateral name ---> ")
                collateral_val = float(input("Collateral value ---> "))
            except ValueError:
                print("Invalid input.")
                input("\nPress Enter to continue...")
                continue
            max_loan = 0.0
            base_fee = 0.0
            if age >= 21 and years >= 2 and not defaults:
                print("YOU PASSED THE BASELINE REQUIREMENTS")
                if credit >= 720:
                    max_loan = revenue * 3
                    print(f"Max loan: {max_loan}")
                    base_fee = max_loan * (0.015 if revenue >= 50000 else 0.025)
                    print(f"Base fee rate: {base_fee}")
                    if collateral_val >= max_loan:
                        print("Collateral is sufficient")
                    else:
                        print(f"Rejected: Insufficient collateral for {collateral_name}")
                    surcharge = base_fee * max_loan
                    if int(collateral_val) % 5000 != 0:
                        surcharge += 250
                        print(f"Additional fee. Surcharge: {surcharge}")
                elif 620 <= credit < 720:
                    max_loan = revenue * 1.5
                    print(f"Max loan: {max_loan}")
                    base_fee = max_loan * (0.02 if years >= 5 else 0.035)
                    print(f"Base fee rate: {base_fee}")
                    if collateral_val >= max_loan:
                        print("Collateral is sufficient")
                    else:
                        print(f"Rejected: Insufficient collateral for {collateral_name}")
                    surcharge = base_fee * max_loan
                    if int(collateral_val) % 5000 != 0:
                        surcharge += 250
                        print(f"Additional fee. Surcharge: {surcharge}")
                elif credit < 620:
                    print("YOUR CREDIT SCORE IS TOO LOW")
            else:
                print("YOU DID NOT PASS THE BASELINE REQUIREMENTS")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")

def for_basic_menu():
    """ Basic for loop with range(n)."""
    while True:
        clear()
        print("=" * 50)
        print("   D1. FOR LOOP BASIC ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Repeat your phrase N times")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            for _ in range(18):
                print("You're so cute")
            print("True!!!")
        elif choice == "2":
            try:
                n = int(input("Times ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            phrase = input("Phrase ---> ")
            for _ in range(n):
                print(phrase)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def for_range_menu():
    """ for loop with range(start, stop)."""
    while True:
        clear()
        print("=" * 50)
        print("   D2. FOR + range(start, stop) ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Custom range")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            for c in range(1, 11):
                print(c, "- I love him")
        elif choice == "2":
            try:
                start = int(input("Start ---> "))
                stop = int(input("Stop ---> "))
            except ValueError:
                print("Please enter integers.")
                input("\nPress Enter to continue")
                continue
            for i in range(start, stop):
                print(i)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def for_step_menu():
    """ for loop with range(start, stop, step)."""
    while True:
        clear()
        print("=" * 50)
        print("   D3. FOR + range(step) ")
        print("=" * 50)
        print("1. Run the code")
        print("2. Custom step")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            for u in range(1, 12, 2):
                print(u, end="hehe")
            print()
        elif choice == "2":
            try:
                start = int(input("Start ---> "))
                stop = int(input("Stop ---> "))
                step = int(input("Step ---> "))
            except ValueError:
                print("Please enter integers.")
                input("\nPress Enter to continue")
                continue
            if step == 0:
                print("Step cannot be 0.")
                input("\nPress Enter to continue")
                continue
            for i in range(start, stop, step):
                print(i, end=" ")
            print()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def nested_for_menu():
    """ Nested for loops."""
    while True:
        clear()
        print("=" * 50)
        print("   D4. NESTED FOR ")
        print("=" * 50)
        print("1. 10x10 grid")
        print("2. Half triangle")
        print("3. Custom grid")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            for x in range(1, 10):
                for _ in range(10, 0, -1):
                    print(x, end="  ")
                print("Cute")
        elif choice == "2":
            for x in range(5):
                for y in range(x):
                    print(y, end=" ")
                print()
        elif choice == "3":
            try:
                rows = int(input("Rows ---> "))
                cols = int(input("Columns ---> "))
            except ValueError:
                print("Please enter integers.")
                input("\nPress Enter to continue")
                continue
            for r in range(rows):
                for c in range(cols):
                    print(f"({r},{c})", end=" ")
                print()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def pattern_menu():
    """All pattern programs."""
    while True:
        clear()
        print("=" * 50)
        print("   D5. NESTED LOOPS - PATTERNS")
        print("=" * 50)
        print("1. Triangle")
        print("2. Triangle + numbers")
        print("3. X pattern")
        print("4. Floyd's triangle")
        print("5. Diamond")
        print("6. Multiplication table")
        print("7. Hollow parallelogram")
        print("8. Hollow diamond")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            for x in range(10, 1, -1):
                for _ in range(1, x):
                    print("*", end=" ")
                print()

        elif choice == "2":
            for x in range(10, 0, -1):
                for _ in range(1, x):
                    print("*", end=" ")
                print("*")
            for x in range(1, 6):
                for _ in range(1, x):
                    print(x, end=" ")
                print(x)

        elif choice == "3":
            for x in range(5):
                for y in range(5):
                    print("*" if (x + y == 4 or x == y) else " ", end=" ")
                print()

        elif choice == "4":
            try:
                size = int(input("Size ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            code = 1
            for i in range(1, size):
                for _ in range(i):
                    print(code, end=" ")
                    code += 1
                print()

        elif choice == "5":
            try:
                n = int(input("Size (odd) ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            if n % 2 == 0:
                n += 1
            for x in range(n):
                d = abs(x - n // 2)
                for y in range(n):
                    if d <= y <= n - 1 - d and (y - d) % 2 == 0:
                        print("*", end="  ")
                    else:
                        print(" ", end="  ")
                print()

        elif choice == "6":
            try:
                n = int(input("Enter columns ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            for x in range(1, 11):
                for y in range(1, n + 1):
                    print(f"{x:2} x {y:2} = {x * y:2}", end="  ")
                print()

        elif choice == "7":
            try:
                n = int(input("Enter column ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            for x in range(n):
                for _ in range(n - 1 - x):
                    print(" ", end=" ")
                for y in range(n):
                    if x == 0 or x == n - 1 or y == 0 or y == n - 1:
                        print("*", end=" ")
                    else:
                        print(" ", end=" ")
                print()

        elif choice == "8":
            try:
                rows = int(input("Enter row size ---> "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            for i in range(1, rows + 1):
                for _ in range(rows - i):
                    print(" ", end=" ")
                for k in range(1, 2 * i):
                    print("*" if k in (1, 2 * i - 1) else " ", end=" ")
                print()
            for i in range(rows - 1, 0, -1):
                for _ in range(rows - i):
                    print(" ", end=" ")
                for k in range(1, 2 * i):
                    print("*" if k in (1, 2 * i - 1) else " ", end=" ")
                print()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def while_flag_menu():
    """ while loop controlled by a boolean flag."""
    while True:
        clear()
        print("=" * 50)
        print("   D6. WHILE WITH FLAG ")
        print("=" * 50)
        print("1. Login loop")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            u, p = "rey", "cute"
            is_login = False
            while not is_login:
                username = input("Username ---> ")
                password = input("Password ---> ")
                if username == "" and password == "":
                    print("Returning to sub menu...")
                    break
                if u == username and p == password:
                    print("LOGIN SUCCESSFUL")
                    is_login = True
                else:
                     print("LOGIN DENIED")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def while_break_menu():
    """ while loop with break and continue."""
    while True:
        clear()
        print("=" * 50)
        print("   D7. WHILE + BREAK/CONTINUE ")
        print("=" * 50)
        print("1. Sum with 3 tries")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            total = 0
            tries = 3
            while tries > 0:
                try:
                    x = int(input("Number (0 to stop) ---> "))
                except ValueError:
                    print("Please enter an integer.")
                    continue
                if x == 0:
                    print("LOOP TERMINATED")
                    print(f"Your total: {total}")
                    break
                total += x
                tries -= 1
                print(f"Current total: {total} | Tries left: {tries}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")

def list_basics_menu():
    """List methods (append, insert, pop, remove) and slicing."""
    while True:
        clear()
        print("=" * 50)
        print("   E1. LIST BASICS ")
        print("=" * 50)
        print("1. Run activity22")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            basket = ["apple", "grapes", "pineapple", "juhoon", "j", "gab"]
            print(f"Initial: {basket}")
            for item in ["mango", "cortis"]:
                basket.append(item)
            print(f"After append: {basket}")
            basket.insert(1, "lemon")
            print(f"After insert: {basket}")
            basket.pop(0)
            print(f"After pop(0): {basket}")
            if "grapes" in basket:
                basket.remove("grapes")
            print(f"After remove: {basket}")
            print(f"basket[6] = {basket[6]}")
            print(f"basket[0] = {basket[0]}")
            print(f"basket[-1] = {basket[-1]}")
            print(f"basket[0:5] = {basket[0:5]}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def list_categories_menu():
    """Categorize items into multiple lists."""
    while True:
        clear()
        print("=" * 50)
        print("   E2. LIST CATEGORIZATION ")
        print("=" * 50)
        print("1. Anime categorizer")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            shonen, korean, isekai, adventure, fantasy = [], [], [], [], []
            while True:
                ans = input("Watch/read anime? (yes/no) ---> ").strip().lower()
                if ans != "yes":
                    print("Goodbye!")
                    break
                print("\n1. Shonen  2. Korean  3. Isekai  4. Adventure  5. Fantasy")
                pick = input("Input ---> ").strip()
                mapping = {"1": ("Shonen", shonen), "2": ("Korean", korean),
                           "3": ("Isekai", isekai), "4": ("Adventure", adventure),
                           "5": ("Fantasy", fantasy)}
                if pick not in mapping:
                    print("Invalid choice.")
                    continue
                name, target = mapping[pick]
                title = input(f"Title for {name}: ").capitalize()
                if title in target:
                    print(f"'{title}' is already in your {name} list.")
                else:
                    target.append(title)
                    print(f"Added! {name} list: {target}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")


def jeepney_menu():
    """Jeepney seat manager (list simulation)."""
    while True:
        clear()
        print("=" * 50)
        print("   E3. JEEPNEY MANAGER ")
        print("=" * 50)
        print("1. Run jeepney simulation")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            route = ["Terminal", "Perez Park", "Pacific Mall"]
            passengers = []
            SEATS, FARE = 6, 13
            total = 0
            while True:
                print(f"\nPassengers: {passengers} ({len(passengers)}/{SEATS})")
                print("1 Sakay  2 Priority  3 Para po!  4 Baba sa pinto  5 Baba sa harap")
                print("6 Seat check  7 Balikan  8 Exit")
                c = input("Choice: ").strip()

                if c == "1":
                    if len(passengers) == SEATS:
                        print("Puno na!")
                    else:
                        name = input("Name: ")
                        passengers.append(name)
                        total += FARE
                        print(f"{name} boarded at the back.")
                elif c == "2":
                    if len(passengers) == SEATS:
                        print("Puno na!")
                    else:
                        name = input("Name: ")
                        passengers.insert(0, name)
                        total += FARE
                        print(f"{name} took the priority seat.")
                elif c == "3":
                    name = input("Who is getting off? ")
                    if name in passengers:
                        passengers.remove(name)
                        print(f"{name} got off. Ingat!")
                    else:
                        print(f"{name} is not on this jeep.")
                elif c == "4":
                    if not passengers:
                        print("The jeep is empty.")
                    else:
                        print(f"{passengers.pop()} got off at the door.")
                elif c == "5":
                    if not passengers:
                        print("The jeep is empty.")
                    else:
                        print(f"{passengers.pop(0)} got off at the front.")
                elif c == "6":
                    for i, p in enumerate(passengers):
                        print(f"Seat {i+1}: {p}")
                elif c == "7":
                    route.reverse()
                    print(f"Route: {route}")
                elif c == "8":
                    print(f"Total fare today: {total}")
                    break
                else:
                    print("Invalid choice.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")

def taga_triangle(number):
    for x in range(number, 0, -1):
        for _ in range(1, x + 1):
            print("*", end=" ")
        print()


def sum_two(x, y):
    return x + y


def box(size):
    for x in range(size + 1):
        for y in range(size + 1):
            if y == 0 or x == 0 or y == size or x == size:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def my_factorial(number):
    fact = 1
    for x in range(number, 0, -1):
        fact *= x
    return fact


def function_library_menu():
    while True:
        clear()
        print("=" * 50)
        print("   F1. FUNCTION LIBRARY")
        print("=" * 50)
        print("1 - TRIANGLE")
        print("2 - SUM OF TWO NUMBERS")
        print("3 - BOX")
        print("4 - FACTORIAL")
        print("0 - Back")
        try:
            choose = int(input("\nWhich option to go ---> "))
        except ValueError:
            print("Please enter a number.")
            input("\nPress Enter to continue")
            continue

        clear()
        if choose == 1:
            print("TAGA TRIANGLE")
            try:
                size = int(input("SIZE OF TRIANGLE --> "))
                taga_triangle(size)
            except ValueError:
                print("Please enter an integer.")
        elif choose == 2:
            print("SUM")
            try:
                x = int(input("Enter first number: "))
                y = int(input("Enter second number: "))
                print(f"Sum of {x} and {y} is {sum_two(x, y)}")
            except ValueError:
                print("Please enter integers.")
        elif choose == 3:
            print("BOX")
            try:
                size = int(input("SIZE OF BOX --> "))
                box(size)
            except ValueError:
                print("Please enter an integer.")
        elif choose == 4:
            print("FACTORIAL")
            try:
                number = int(input("Enter number: "))
                print(f"Factorial of {number} is {my_factorial(number)}")
            except ValueError:
                print("Please enter an integer.")
        elif choose == 0:
            break
        else:
            print("Invalid choice. Please select 1-4 or 0.")
        input("\nPress Enter to continue")


def functions_demo_menu():
    while True:
        clear()
        print("=" * 50)
        print("   F2. FUNCTIONS EXPLAINED")
        print("=" * 50)
        print("1. taga_triangle(n) ")
        print("2. sum(x, y)        ")
        print("3. box(n)           ")
        print("4. my_factorial(n)  ")
        print("5. Show source of all functions")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                n = int(input("Size: "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            print(f"\ntaga_triangle({n}):")
            taga_triangle(n)
        elif choice == "2":
            try:
                x = int(input("First: "))
                y = int(input("Second: "))
            except ValueError:
                print("Please enter integers.")
                input("\nPress Enter to continue")
                continue
            print(f"sum({x}, {y}) = {sum_two(x, y)}")
        elif choice == "3":
            try:
                n = int(input("Size: "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            print(f"\nbox({n}):")
            box(n)
        elif choice == "4":
            try:
                n = int(input("Number: "))
            except ValueError:
                print("Please enter an integer.")
                input("\nPress Enter to continue")
                continue
            if n < 0:
                print("Factorial is undefined for negative numbers.")
            else:
                print(f"my_factorial({n}) = {my_factorial(n)}")
        elif choice == "5":
            print("def taga_triangle(number):")
            print("    for x in range(number, 0, -1):")
            print("        for y in range(1, x + 1):")
            print("            print('*', end=' ')")
            print("        print()")
            print()
            print("def sum(x, y):")
            print("    return x + y")
            print()
            print("def box(size):")
            print("    for x in range(size + 1):")
            print("        for y in range(size + 1):")
            print("            if y == 0 or x == 0 or y == size or x == size:")
            print("                print('*', end=' ')")
            print("            else:")
            print("                print(' ', end=' ')")
            print("        print()")
            print()
            print("def my_factorial(number):")
            print("    fact = 1")
            print("    for x in range(number, 0, -1):")
            print("        fact *= x")
            print("    return fact")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue")

def snake_menu():
    """snake_game.py — Launch the pygame snake game (requires pygame)."""
    while True:
        clear()
        print("=" * 50)
        print("   G1. SNAKE GAME (snake_game.py)")
        print("=" * 50)
        print("1. Launch snake game (it requires pygame)")
        print("0. Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            try:
                import pygame  # noqa: F401
            except ImportError:
                print("pygame is not installed.")
                print("Install it with:  pip install pygame")
                input("\nPress Enter to continue")
                continue
            try:
                game_code = r'''
import random
import pygame

GAME_TITLE = "Snake"
CELL_SIZE = 25
GRID_WIDTH = 24
GRID_HEIGHT = 18
SPEED = 8
SPEED_INCREASE = 1
MAX_SPEED = 25
START_LENGTH = 3
POINTS_PER_FOOD = 1
GROW_PER_FOOD = 1
WALLS_KILL = False

BACKGROUND_COLOR = (190, 145, 160)
GRID_COLOR = (32, 38, 56)
SNAKE_COLOR = (90, 200, 120)
HEAD_COLOR = (50, 150, 80)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (240, 240, 240)

pygame.init()
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

def new_game():
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = [(start_x - i, start_y) for i in range(START_LENGTH)]
    direction = (1, 0)
    food = place_food(snake)
    return snake, direction, food, 0, 0

def place_food(snake):
    while True:
        spot = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if spot not in snake:
            return spot

def draw_square(position, color):
    x, y = position
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect, border_radius=5)

def draw_text(text, y):
    image = font.render(text, True, TEXT_COLOR)
    screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))

def draw_game(snake, food, score):
    screen.fill(BACKGROUND_COLOR)
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))
    draw_square(food, FOOD_COLOR)
    for part in snake[1:]:
        draw_square(part, SNAKE_COLOR)
    draw_square(snake[0], HEAD_COLOR)
    draw_text("Score: " + str(score), 10)

snake, direction, food, score, grow = new_game()
current_speed = SPEED
game_over = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_a:
                    snake, direction, food, score, grow = new_game()
                    current_speed = SPEED
                    game_over = False
                elif event.key == pygame.K_q:
                    running = False
            elif event.key in (pygame.K_UP, pygame.K_r) and direction != (0, 1):
                direction = (0, -1)
            elif event.key in (pygame.K_DOWN, pygame.K_f) and direction != (0, -1):
                direction = (0, 1)
            elif event.key in (pygame.K_LEFT, pygame.K_d) and direction != (1, 0):
                direction = (-1, 0)
            elif event.key in (pygame.K_RIGHT, pygame.K_g) and direction != (-1, 0):
                direction = (1, 0)

    if not game_over:
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        if WALLS_KILL:
            if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
                game_over = True
        else:
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)
        if new_head in snake:
            game_over = True
        if not game_over:
            snake.insert(0, new_head)
            if new_head == food:
                score += POINTS_PER_FOOD
                grow += GROW_PER_FOOD
                food = place_food(snake)
                current_speed = min(current_speed + SPEED_INCREASE, MAX_SPEED)
            if grow > 0:
                grow -= 1
            else:
                snake.pop()

    draw_game(snake, food, score)
    if game_over:
        draw_text("GAME OVER", HEIGHT // 2 - 40)
        draw_text("Score: " + str(score) + "   A = play again   Q = quit", HEIGHT // 2)
    pygame.display.flip()
    clock.tick(current_speed)

pygame.quit()
'''
                exec(compile(game_code, "<snake_game>", "exec"), {"__name__": "__snake__"})
            except Exception as e:
                print(f"Snake game error ({type(e).__name__}): {e}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue...")


def run_user_program():
    clear()
    print("=" * 50)
    print("   RUN YOUR OWN PROGRAM")
    print("=" * 50)
    print("Type your Python code. Enter an EMPTY line TWICE to execute, 'back' to return.")
    lines = []
    while True:
        try:
            line = input(">>> ")
        except EOFError:
            break
        if line.strip().lower() == "back":
            return
        if line == "":
            if lines and lines[-1] == "":
                break
        lines.append(line)
    while lines and lines[-1] == "":
        lines.pop()
    code = "\n".join(lines)
    if not code.strip():
        print("No code entered.")
        input("\nPress Enter to continue...")
        return
    print("\n--- OUTPUT ---")
    try:
        exec(compile(code, "<user_program>", "exec"), {"__name__": "__user__"})
    except SyntaxError as e:
        print(f"SyntaxError: {e}")
    except NameError as e:
        print(f"NameError: {e}")
    except TypeError as e:
        print(f"TypeError: {e}")
    except Exception as e:
        print(f"Error ({type(e).__name__}): {e}")
    print("--- END OUTPUT ---")
    input("\nPress Enter to continue...")


def command_reference_menu():
    """Reference guide for Python commands actually used in this program."""
    while True:
        clear()
        print("=" * 55)
        print("   PYTHON COMMAND REFERENCE (used in this program)")
        print("=" * 55)
        print("1.  print() / input() / f-strings")
        print("2.  Type conversion: int(), float(), eval()")
        print("3.  type() and .__name__")
        print("4.  String methods (strip, lower, capitalize, replace, slicing)")
        print("5.  List methods (append, insert, pop, remove, reverse)")
        print("6.  len(), range(), enumerate()")
        print("7.  Math operators (+, -, *, /, //, %, **)")
        print("8.  Conditionals & Booleans (if, and, or, not)")
        print("9.  Loops (for, while, break, continue)")
        print("10. Functions (def, return)")
        print("11. Error handling (try, except)")
        print("12. Modules (import os, import getpass, import pygame)")
        print("13. os.system() and clear()")
        print("14. exec() and compile()")
        print("0.  Back")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            print("print('Hello')          -> displays text")
            print("print(x, end=' ')       -> no newline")
            print("name = input('Name: ')  -> reads string")
            print("f'{x} + 5 = {x + 5}'    -> f-string formatting")
            print("f'{val!r}'              -> repr() of value")
            print("f'{x:.2f}'              -> 2 decimal places")
            print("f'{d:>5}'               -> right-align width 5")

        elif choice == "2":
            print("int('25')      -> 25")
            print("float('3.5')   -> 3.5")
            print("eval('5 + 3')  -> 8      (evaluate expression)")
            print("eval(input())  -> auto-detect type from user input")
            

        elif choice == "3":
            print("type(5)            -> <class 'int'>")
            print("type('hi')         -> <class 'str'>")
            print("type(True)         -> <class 'bool'>")
            print("type(val).__name__ -> 'int', 'str', 'float', 'bool'")
            

        elif choice == "4":
            print("s.strip()          -> remove whitespace")
            print("s.lower()          -> lowercase")
            print("s.capitalize()     -> first letter upper")
            print("s.replace(a, b)    -> swap text")
            print("s.replace('\\\\n','\\n') -> interpret escape sequence")
            print("s[:-2]             -> slicing (drop last 2 chars)")

        elif choice == "5":
            print("lst.append(x)      -> add to end")
            print("lst.insert(i, x)   -> insert at index")
            print("lst.pop()          -> remove & return last")
            print("lst.pop(0)         -> remove & return first")
            print("lst.remove(x)      -> remove first match")
            print("lst.reverse()      -> reverse in place")
            print("x in lst           -> membership test")
            print("lst[0:5]           -> slicing")

        elif choice == "6":
            print("len(lst)           -> length / item count")
            print("range(n)           -> 0,1,2,...,n-1")
            print("range(start, stop) -> start..stop-1")
            print("range(start, stop, step) -> with step")
            print("enumerate(lst)     -> (index, value) pairs")
        
        elif choice == "7":
            print("+  addition        a + b")
            print("-  subtraction     a - b")
            print("*  multiplication  a * b")
            print("/  division        a / b  (always float)")
            print("// floor division  a // b (integer quotient)")
            print("%  modulo          a % b  (remainder)")
            print("** exponent        a ** b")

        elif choice == "8":
            print("if / elif / else   -> branching")
            print("and                -> both true")
            print("or                 -> either true")
            print("not                -> invert")
            print("== != > < >= <=    -> comparisons")
            print("in / not in        -> membership")
            print("'A' if cond else 'B' -> ternary expression")

        elif choice == "9":
            print("for x in range(n): -> counted loop")
            print("for x in lst:      -> iterate list")
            print("while cond:        -> condition loop")
            print("break              -> exit loop")
            print("continue           -> skip to next iteration")

        elif choice == "10":
            print("def name(args):    -> define function")
            print("return value       -> send result back")

        elif choice == "11":
            print("try:                    -> attempt risky code")
            print("except ValueError:      -> catch specific error")
            print("except Exception as e:  -> catch all with message")
            print("except ImportError:     -> missing module (getpass, pygame)")
            print("except EOFError:        -> input stream ended (Ctrl+D)")
            print("except KeyboardInterrupt: -> user pressed Ctrl+C")

        elif choice == "12":
            print("import os          -> system/terminal ops")
            print("import getpass     -> hidden password input (inside try)")
            print("import pygame      -> snake game (inside try)")

        elif choice == "13":
            print("os.system('cls' if os.name == 'nt' else 'clear')")
            print("  -> clears screen on Windows / Linux / macOS")
            print("os.name == 'nt'    -> True on Windows")

        elif choice == "14":
            print("compile(code, '<name>', 'exec') -> compile to code object")
            print("exec(code, globals_dict)        -> run compiled code")
            print("WARNING: exec() is powerful - only run trusted code!")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        input("\nPress Enter to continue...")


def main_menu():
    menu_map = {
        "1": hello_menu, "2": datatypes_menu, "3": escape_menu,
        "4": eval_type_menu, "5": strings_menu, "6": ascii_art_menu,
        "7": arithmetic_menu, "8": assignment_menu, "9": relational_menu,
        "10": logical_menu, "11": money_menu,
        "12": if_else_menu, "13": getpass_menu, "14": if_elif_menu, "15": nested_menu,
        "16": for_basic_menu, "17": for_range_menu, "18": for_step_menu,
        "19": nested_for_menu, "20": pattern_menu,
        "21": while_flag_menu, "22": while_break_menu,
        "23": list_basics_menu, "24": list_categories_menu, "25": jeepney_menu,
        "26": function_library_menu, "27": functions_demo_menu,
        "28": snake_menu, "29": run_user_program,
        "30": command_reference_menu,
    }

    while True:
        clear()
        print("=" * 55)
        print("---- A. BASICS & STRINGS ----")
        print("1.  Hello World!")
        print("2.  Data Types                          ")
        print("3.  Escape Sequences                    ")
        print("4.  eval() & type()                     ")
        print("5.  String Concatenation & Input        ")
        print("6.  ASCII Art                           ")
        print("---- B. OPERATORS ----")
        print("7.  Arithmetic Operators                ")
        print("8.  Compound Assignment                 ")
        print("9.  Relational Operators                ")
        print("10. Logical Operators                   ")
        print("11. Money Breakdown                     ")
        print("---- C. CONDITIONALS ----")
        print("12. if / else                           ")
        print("13. if / else + getpass                 ")
        print("14. if / elif / else                    ")
        print("15. Nested Conditionals                 ")
        print("---- D. LOOPS ----")
        print("16. for loop (basic)                    ")
        print("17. for + range(start, stop)            ")
        print("18. for + range(step)                   ")
        print("19. Nested for                          ")
        print("20. Nested loops - Patterns             ")
        print("21. while with flag                     ")
        print("22. while + break/continue              ")
        print("---- E. LISTS ----")
        print("23. List Basics                         ")
        print("24. List Categorization                 ")
        print("25. Jeepney Manager                     ")
        print("---- F. FUNCTIONS ----")
        print("26. Function Library (mini menu)        ")
        print("27. Functions Explained                 ")
        print("---- G. GAME & OTHER ----")
        print("28. Snake Game")
        print("29. Try your own program")
        print("30. Python Command Reference            ")
        print("31. Exit")
        print("=" * 55)

        try:
            choice = input("Enter your choice (1-31): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye")
            break

        if choice == "31":
            clear()
            print("\nThank you for using my menu. Goodbye")
            break
        elif choice in menu_map:
            menu_map[choice]()
        else:
            print("Invalid choice. Please enter 1-31.")
            input("Press Enter to continue")


if __name__ == "__main__":
    main_menu()