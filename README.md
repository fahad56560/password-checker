# Password Strength Checker (RP01 Final Project)

Checks how strong a **test** password is (score 0-6, WEAK / MEDIUM / STRONG) and gives tips.
Passwords are never saved. Only the result (length, score, label) goes to `results.csv`.

## Files
| File | What it does |
|---|---|
| `password_checker.py` | All the logic (functions) + terminal version |
| `test_password.py` | `assert` tests (normal, boundary, bad input) |
| `common_passwords.txt` | Common passwords the program reads |
| `index.html` | Browser version: runs the same Python code with Pyodide |

## Run in the terminal
```
python password_checker.py
python test_password.py
```

## Run the website on your computer
Opening `index.html` by double-click will not work. Use a small local server:
```
python -m http.server 8000
```
Then open http://localhost:8000

## Live site
(Cloudflare Pages link here)

## Version
v1.0 (release candidate)

## Evidence index
| Criterion | Evidence |
|---|---|
| SC1 (score and label) | `test_password.py`: score_password and strength_label tests |
| SC2 (common password) | `test_password.py`: `strength_label(6, is_common=True)`, `common_passwords.txt` |
| SC3 (bad input, no password saved) | `ask_password()` and the "no password saved" test |

## Known limitations
- History is kept in the browser of the person who uses it, not on a server.
- The score is based on simple rules; it does not measure real cracking time.
- The common-password list is short (20 examples).
