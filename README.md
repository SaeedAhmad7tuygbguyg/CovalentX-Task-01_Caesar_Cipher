# Task 01: Caesar Cipher Tool 🔐

This repository contains a Python-based **Caesar Cipher Tool** developed as part of the **CovalentX Cybersecurity Internship**. The tool allows users to encrypt and decrypt secret messages using a mathematical shift algorithm.

## 🛠️ Technologies Used
* **Python**: Core programming language used for the encryption/decryption logic[cite: 1].
* **Markdown**: Used for creating this professional documentation and README file[cite: 1].
* **Git & GitHub**: Used for version control and project hosting[cite: 1].
* **CLI (Command Line Interface)**: Used for running the script and managing files via PowerShell/Bash[cite: 1].

## ✨ Features
* **Dual Mode:** Perform both encryption and decryption.
* **Custom Shift Value:** Users can input any integer value (1-25) as the cipher key.
* **Preserves Integrity:** Non-alphabetic characters (spaces, numbers, symbols) remain unchanged.
* **Case Sensitivity:** Maintains the original case of letters.

## 🚀 How it Works
The Caesar Cipher works by shifting each letter in the message by a fixed number of positions down the alphabet. 
* **Encryption:** `New Position = (Original Position + Shift) % 26`
* **Decryption:** `New Position = (Original Position - Shift) % 26`



## 💻 Running the Tool
Run the script using the following command in your terminal:
```bash
python caesar_cipher.py