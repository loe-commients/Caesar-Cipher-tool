🛡️ Caesar Cipher Auto-Cracker

A professional Python utility to encrypt and automatically decrypt Caesar ciphers. This tool doesn't just guess; it uses **Frequency Analysis** and **Chi-Squared statistics** to scientifically identify the original message without needing a key.

---

## 🚀 Features

* **Encryption Mode**: Securely shift your text by a manual key (1-25).
* **Auto-Decrypt Mode**: Crack any ciphertext automatically using linguistic modeling.
* **Chi-Squared Ranking**: See the top candidates ranked by mathematical "best-fit."
* **Confidence Meter**: Get a rating (High/Med/Low) on how likely the crack is successful.
* **Clean Dashboard**: A sleek terminal-based UI inspired by modern security tools.

---

## 🧠 How It Works (The Simple Version)

If you're explaining this tool to someone, here is the three-step logic it follows:

### 1. The Math (Shifting)
At its core, a Caesar Cipher is just a "rotation." If the shift is 1, **A** becomes **B**, **B** becomes **C**, and so on. To decrypt, we just rotate backward.

### 2. The Fingerprint (Frequency Analysis)
```

Every language has a unique "fingerprint." In English, certain letters appear way more often than others:
* **Common**: E, T, A, O, I, N
* **Rare**: Z, Q, X, J
```

The code knows these standard percentages. When it looks at an encrypted message, it counts the letters to see if they match this English fingerprint.

### 3. The Winner (Chi-Squared Test)
```

The script is a **brute-force engine**. It generates all 26 possible rotations of the message. For each one, it calculates a **Chi-Squared ($\\\\chi^2$) score**:
* **Low Score**: The letter distribution looks exactly like natural English. (The Winner!)
* **High Score**: The letter distribution looks like random gibberish.
```

---

## 📋 Installation & Usage

### Prerequisites
- Python 3.x

### Quick Start
1. Clone the repository:

```

```text
File saved as README-v2.md

```bash
   git clone [https://github.com/yourusername/caesar-cracker.git](https://github.com/yourusername/caesar-cracker.git)

```

2. Run the script:
```bash
python caesar_tool.py

```



## 📜 License
```
This project is open-source and available under the MIT License.
"""

file_path_v2 = "README-v2.md"
with open(file_path_v2, "w", encoding="utf-8") as f:
f.write(updated_readme_content)

print(f"File saved as {file_path_v2}")
```