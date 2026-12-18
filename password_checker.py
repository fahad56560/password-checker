"""
Password Strength Checker - RP01 Final Project
User: a student who makes new accounts and does not know if a password is strong.
Safety: passwords are NEVER saved. Only the result (length, score, label) is saved.
Use made-up test passwords only.
"""

COMMON_FILE = "common_passwords.txt"   # list of very common passwords (read)
RESULTS_FILE = "results.csv"           # history of results, no passwords (write)
SYMBOLS = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"


def score_password(password):
    """
    Give a password a score from 0 to 6.

    Parameter:
        password (str): the password to check (not empty).
    Returns:
        int: one point for each rule it meets:
             8+ characters, 12+ characters, a small letter,
             a capital letter, a digit, a symbol.
    Raises:
        ValueError: if password is not text or is empty.
    """
    if not isinstance(password, str) or password == "":
        raise ValueError("password must be non-empty text")
    found = set()  # which kinds of character the password has
    for char in password:
        if char.islower():
            found.add("lower")
        elif char.isupper():
            found.add("upper")
        elif char.isdigit():
            found.add("digit")
        elif char in SYMBOLS:
            found.add("symbol")
    return (len(password) >= 8) + (len(password) >= 12) + len(found)


def strength_label(score, is_common=False):
    """
    Turn a score into a label.

    Parameters:
        score (int): a score from 0 to 6.
        is_common (bool): True if the password is in the common list.
    Returns:
        str: "WEAK", "MEDIUM" or "STRONG". A common password is always "WEAK".
    Raises:
        ValueError: if score is not a whole number from 0 to 6.
    """
    if not isinstance(score, int) or isinstance(score, bool) or not 0 <= score <= 6:
        raise ValueError("score must be a whole number from 0 to 6")
    if is_common or score <= 2:
        return "WEAK"
    elif score <= 4:
        return "MEDIUM"
    else:
        return "STRONG"


def get_tips(password):
    """
    List what the user can do to make the password stronger.

    Parameter:
        password (str): the password to check (not empty).
    Returns:
        list: tips as text. Empty list if nothing is missing.
    """
    if not isinstance(password, str) or password == "":
        raise ValueError("password must be non-empty text")
    tips = []
    if len(password) < 8:
        tips.append("Use at least 8 characters (12+ is better).")
    elif len(password) < 12:
        tips.append("Make it 12 characters or longer.")
    rules = [(str.islower, "Add a small letter (a-z)."),
             (str.isupper, "Add a capital letter (A-Z)."),
             (str.isdigit, "Add a number (0-9)."),
             (lambda char: char in SYMBOLS, "Add a symbol like ! @ # $.")]
    for has_kind, tip in rules:
        if not any(has_kind(char) for char in password):
            tips.append(tip)
    return tips


def load_common(file_name):
    """
    Read the list of common passwords from a text file (one per line).

    Parameter:
        file_name (str): the file to read.
    Returns:
        list: common passwords in lower case (empty list if file is missing).
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return [line.strip().lower() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"Note: {file_name} not found, common-password check is off.")
        return []


def save_result(file_name, length, score, label):
    """
    Add one result line to the results file. The password itself is NOT saved.

    Parameters:
        file_name (str): the file to add to.
        length (int): password length.
        score (int): score from 0 to 6.
        label (str): "WEAK", "MEDIUM" or "STRONG".
    Returns:
        str: the line that was written.
    """
    if label not in ("WEAK", "MEDIUM", "STRONG"):
        raise ValueError("label must be WEAK, MEDIUM or STRONG")
    line = f"{length},{score},{label}\n"
    with open(file_name, "a", encoding="utf-8") as file:
        file.write(line)
    return line


def count_labels(file_name):
    """
    Count how many results of each label are in the results file.

    Parameter:
        file_name (str): the file to read.
    Returns:
        dict: like {"WEAK": 2, "MEDIUM": 1, "STRONG": 3}. Broken lines are skipped.
    """
    counts = {"WEAK": 0, "MEDIUM": 0, "STRONG": 0}
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3 and parts[2] in counts:
                    counts[parts[2]] += 1
    except FileNotFoundError:
        pass  # no history yet
    return counts


# ---------- program actions ----------

def ask_password():
    """Ask until the user types a password with no spaces. Returns it."""
    while True:
        password = input("Type a TEST password (not a real one): ")
        if password == "":
            print("  Please type something.")
        elif " " in password:
            print("  Please do not use spaces.")
        else:
            return password


def check_once(common):
    """Check one password, print the result and tips, save the result. Returns the label."""
    password = ask_password()
    score = score_password(password)
    is_common = password.lower() in common
    label = strength_label(score, is_common)
    print(f"\nScore: {score}/6  ->  {label}")
    if is_common:
        print("  Warning: this is a very common password. Never use it.")
    tips = get_tips(password)
    print("How to make it stronger:" if tips else "Great! It meets every rule.")
    for tip in tips:
        print("  -", tip)
    save_result(RESULTS_FILE, len(password), score, label)
    return label


def show_history():
    """Print how many WEAK, MEDIUM and STRONG results were saved. Returns the counts."""
    counts = count_labels(RESULTS_FILE)
    total = sum(counts.values())
    print(f"\nChecked so far: {total}" if total else "No results saved yet.")
    for label, number in counts.items():
        if total:
            print(f"  {label:<7}{number}")
    return counts


def main():
    """Run the menu loop until the user chooses to exit."""
    common = load_common(COMMON_FILE)
    print("=== Password Strength Checker ===")
    print("Use made-up passwords only. Passwords are never saved.")
    while True:
        print("\n1) Check a password  2) Show history  3) Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            check_once(common)
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("  Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
