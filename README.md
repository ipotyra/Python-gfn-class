# Python Exercises

A collection of scripts written during my Python classes (beginner level), covering basic syntax, input/output, operators, functions, and a couple of small practice programs.

## Contents

**Basics**
`HalloWelt.py` · `1try.py` · `inputname.py` · `aufgabe1.py` · `numbers.py` · `zeichenkette.py`

**Operators**
`Operatoren.py`

**Functions**
`funktionen (1).py`

**Mini-projects**
`aasas.py` (GCD calculator) · `main 2.py` (BMI calculator) · `eikauflist.py` (shopping price calculator)

## How to run

Each file is independent. To run one, use:

```bash
python file_name.py
```

Some scripts ask for keyboard input (`input()`), so run them from a terminal.

## Known issues

- **`Operatoren.py`** — the word `ArithmeticError` was accidentally typed into two lines, causing a syntax error; also uses `&` instead of `%` for the modulo operation.
- **`eikauflist.py`** — incomplete: doesn't calculate the discounted price, doesn't print a result, and the `try` block is missing `except`/`finally`.

## Requirements

- Python 3.8+ (some files use positional-only parameters `/`, available from Python 3.8 onward)
