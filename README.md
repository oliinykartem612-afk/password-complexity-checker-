# Password Complexity Checker (Python)

Simple Python script that checks how strong your password is.  
It also encrypts (hashes + salts) the password before logging, so the **real password is never stored**.

---

## What It Does

- Checks if the password is at least 8 characters long.  
- Looks for:
  - lowercase letters  
  - uppercase letters  
  - numbers  
  - special characters like `!@#$%^&*() etc.`  
- Gives a result like:
  - `weak password`  
  - `medium strength`  
  - `strong password`  
- Adds a random **salt**, hashes the password with `sha256`,  
  and saves only the **hash + salt** into `password_log.txt`.

---

## How to Run

1. Put `password_complexity_checker.py` into a folder (for example `password-complexity-checker`).  
2. Open terminal in that folder and run:

   ```bash
   python password_complexity_checker.py
