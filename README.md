# 🔐 Password Generator

A simple and interactive Python password generator that allows the user to create random passwords by choosing the number of letters, numbers, and symbols.

This project was built as a Python practice project to improve my understanding of randomization, strings, lists, input validation, loops, and exception handling.

---

## ✨ Features

- 🔢 Choose the total password length.
- 🔤 Choose the number of letters.
- 🔢 Choose the number of numbers.
- 🔣 Choose the number of symbols.
- 🔀 Randomly shuffle the generated characters.
- ❌ Validate user input.
- 🛡️ Handle invalid numeric input using `try/except`.
- 💡 Display basic tips for creating strong passwords.
- 👋 Display a welcome and goodbye message.

---

## 🛠️ Technologies Used

- Python 3
- `random`
- `string`

---

## 📋 How It Works

The user is asked to enter:

1. The total number of characters.
2. The number of letters.
3. The number of numbers.
4. The number of symbols.

The program checks that:

```text
letters + numbers + symbols = total characters
