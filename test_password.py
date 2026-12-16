"""assert tests: a normal case, a boundary case and a bad input for each function."""
import os
from password_checker import (score_password, strength_label, get_tips,
                              load_common, save_result, count_labels)


def raises_value_error(function, *args):
    """Return True if calling function(*args) raises ValueError."""
    try:
        function(*args)
    except ValueError:
        return True
    return False


# ---- score_password ----
assert score_password("Hello2024!") == 5          # normal: 8+, lower, upper, digit, symbol
assert score_password("Abcdefg1") == 4            # boundary: exactly 8 characters
assert score_password("Abcdef1") == 3             # boundary: 7 characters (no length point)
assert score_password("Abcdefghij1!") == 6        # boundary: exactly 12 characters, full score
assert score_password("a") == 1                   # boundary: shortest password
assert raises_value_error(score_password, "")     # bad: empty
assert raises_value_error(score_password, 12345)  # bad: not text

# ---- strength_label ----
assert strength_label(4) == "MEDIUM"              # normal
assert strength_label(2) == "WEAK"                # boundary: last WEAK score
assert strength_label(3) == "MEDIUM"              # boundary: first MEDIUM score
assert strength_label(5) == "STRONG"              # boundary: first STRONG score
assert strength_label(6, is_common=True) == "WEAK"  # common password is always WEAK
assert raises_value_error(strength_label, 7)      # bad: too high
assert raises_value_error(strength_label, -1)     # bad: negative
assert raises_value_error(strength_label, "5")    # bad: not a number

# ---- get_tips ----
assert get_tips("hello") == [                     # normal
    "Use at least 8 characters (12+ is better).",
    "Add a capital letter (A-Z).",
    "Add a number (0-9).",
    "Add a symbol like ! @ # $."]
assert get_tips("Abcdefghij1!") == []             # boundary: nothing missing
assert raises_value_error(get_tips, "")           # bad: empty

# ---- load_common ----
test_common = "test_common.txt"
with open(test_common, "w", encoding="utf-8") as f:
    f.write("123456\n\nQWERTY\n")
assert load_common(test_common) == ["123456", "qwerty"]   # normal (blank line skipped, lower case)
with open(test_common, "w", encoding="utf-8") as f:
    f.write("")
assert load_common(test_common) == []                     # boundary: empty file
assert load_common("no_such_file.txt") == []              # bad: missing file
os.remove(test_common)

# ---- save_result + count_labels ----
test_results = "test_results.csv"
if os.path.exists(test_results):
    os.remove(test_results)
assert count_labels(test_results) == {"WEAK": 0, "MEDIUM": 0, "STRONG": 0}  # boundary: no file
assert save_result(test_results, 10, 5, "STRONG") == "10,5,STRONG\n"         # normal
save_result(test_results, 4, 1, "WEAK")
assert count_labels(test_results) == {"WEAK": 1, "MEDIUM": 0, "STRONG": 1}
with open(test_results, "a", encoding="utf-8") as f:
    f.write("broken line\n8,3,GREAT\n")                                       # bad lines
assert count_labels(test_results) == {"WEAK": 1, "MEDIUM": 0, "STRONG": 1}  # skipped
assert raises_value_error(save_result, test_results, 8, 3, "GREAT")         # bad label
with open(test_results, "r", encoding="utf-8") as f:
    assert "Hello" not in f.read()                                          # no password saved
os.remove(test_results)

print("All tests passed")
