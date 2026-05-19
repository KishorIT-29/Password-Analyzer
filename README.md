# Password Strength Checker

A Cyber Security GUI application that evaluates the strength of user-entered passwords using Python and CustomTkinter.

## Features

- **Password Strength Analysis**: Evaluates password complexity based on multiple criteria
- **Length Check**: Ensures minimum 8 characters
- **Complexity Checks**: 
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- **Entropy Score Calculation**: Measures password randomness
- **SHA-256 Hashing**: Displays hashed password
- **Common Password Detection**: Identifies weak, commonly-used passwords
- **Real-time Suggestions**: Provides recommendations for improvement

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/KishorIT-29/Password-Analyzer.git
cd Password-Analyzer
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python password_checker.py
```

1. Enter a password in the text field
2. Click "Check Password"
3. View the analysis results including:
   - Password Strength (Weak/Medium/Strong)
   - Entropy Score
   - SHA-256 Hash
   - Improvement suggestions

## Password Strength Criteria

- **Very Weak**: Common passwords (e.g., "password", "123456", "admin")
- **Weak**: Score ≤ 2 (missing multiple complexity requirements)
- **Medium**: Score 3-4 (meets most requirements)
- **Strong**: Score 5 (meets all requirements)

## Security Notes

- This tool uses SHA-256 hashing for demonstration purposes
- Passwords are processed locally and not stored or transmitted
- For production use, implement proper password storage with salt and modern hashing algorithms (bcrypt, Argon2)

## Requirements

See `requirements.txt` for all dependencies.

## License

MIT License

## Author

Kishor
