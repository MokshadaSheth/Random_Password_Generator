```md
# 🔐 Random Password Generator (Command Line)

A simple and secure **command-line password generator** built using Python.  
This tool generates random passwords based on user-defined criteria and supports copying the password directly to the clipboard.

---

## 📌 Features

- Generate random passwords of custom length
- Select character types:
  - Lowercase letters (`a-z`)
  - Uppercase letters (`A-Z`)
  - Digits (`0-9`)
  - Symbols (`!@#$%^&*`, etc.)
- Input validation for safe and correct usage
- Optional clipboard copy feature
- Cross-platform support

---

## 🛠️ Technologies Used

- Python 3
- `random` module
- `string` module
- `pyperclip` library (for clipboard support)

---

## 📂 Project Structure

```

password_generator/
│
├── password_generator.py
└── README.md

````

---

## 🚀 How to Run

### 1️⃣ Install Dependency
```bash
pip install pyperclip
````

or

```bash
python -m pip install pyperclip
```

---

### 2️⃣ Run the Program

```bash
python password_generator.py
```

---

## 🧑‍💻 Sample Output

```
Enter password length: 12
Include lowercase letters (y/n): y
Include uppercase letters (y/n): y
Include digits (y/n): y
Include symbols (y/n): n

Generated Password: A9xP2kL7qZB
Copy password to clipboard? (y/n): y
✅ Password copied to clipboard!
```

---

## ✅ Validation Rules

* Password length must be greater than 0
* At least one character type must be selected

---

## 📋 Clipboard Support

* If selected, the generated password is copied to the clipboard
* Paste using `Ctrl + V`

---

## ⚠ Linux Note

If clipboard copy does not work:

```bash
sudo apt install xclip
```

---

## 🌱 Future Enhancements

* Strong password enforcement
* Exclude ambiguous characters
* Password strength indicator
* Generate multiple passwords
* GUI version using Tkinter

---

## 👩‍💻 Author

**Mokshada Sheth**
B.E. Computer Engineering
PICT, Pune
