#  Password Strength Analyzer

A simple Python command-line application that analyzes the strength of a password based on multiple security criteria. It provides a score, strength level, improvement suggestions, and saves results to a log file.

---

##  Features

- Analyze password strength
- Score passwords on a scale of **0–10**
- Strength labels:
  - Weak
  - Medium
  - Strong
- Personalized improvement suggestions
- Password masking for secure logging
- Timestamped log file
- Colored terminal output using **Colorama**
- Continuous CLI until the user types `exit`

---

##  Password Evaluation Criteria

The analyzer checks for:

- Minimum password length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

---

##  Technologies Used

- Python 3
- Colorama

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/saadtanveer-2007/Password-Strength-Analyzer.git
```

Move into the project folder:

```bash
cd Password-Strength-Analyzer
```

Install the required package:

```bash
pip install -r requirements.txt
```

---

##  Running the Program

```bash
python main.py
```

---

##  Example Output

```text
=== Password Strength Analyzer ===
Type 'exit' at any time to quit.

Enter a password to analyze: Abcdefgh1!

--------------------------------------------
Score: 9/10
Strength: Strong
Suggestions:
- None. Your password is strong!
--------------------------------------------
Result saved to password_log.txt

Enter a password to analyze: exit
Goodbye!
```

---

##  Project Structure

```
Password-Strength-Analyzer
│
├── analyzer.py
├── main.py
├── requirements.txt
└── README.md
```

## Screenshot

![Password Strength Analyzer](images/screenshot.png)

---

##  Author

**Saad Tanveer**

GitHub: https://github.com/saadtanveer-2007
