# Double Pendulum TRNG: Chaotic Hybrid True Random Number Generator

## 中文版README文档
## Chinese README Document
[README.md](README-CN.md)

# double-pendulum-trng
Double pendulum chaos hybrid true 16-digit random number generator based on Python standard library

## Project Introduction
This tool uses the **double pendulum chaotic dynamics model** as the base entropy source, and incorporates hardware true random noise from the operating system to generate fixed 16-digit pure numeric random strings.
- Chaotic Characteristics: Tiny changes to the initial angles of two pendulums create massive trajectory deviations after 200 iterations, delivering strong randomness.
- Hybrid True Randomness: System hardware entropy is integrated. **Identical input angles produce completely different outputs every run**, eliminating the reproducible flaw of pure mathematical chaos models.
- No Third-Party Dependencies: Only Python built-in standard libraries are used, compatible with Windows, Linux, macOS and Termux.
- Dual operation mode: two startup modes, interactive input and command line parameter transfer, are supported;
- Automatic Logging: Input angles and generated random results are auto-saved to a local log file.

## Glossary
1. `double-pendulum`: Double pendulum, the core physical chaotic model of this project
2. `TRNG`: True Random Number Generator
3. `pend_rand.py`: Main program file. `pend` = pendulum, `rand` = random

## Environment Dependencies
1. Python 3.6 or higher
2. Built-in modules: `math` / `hashlib` / `secrets` / `sys`

## Usage

1. Interactive Mode

```bash
python pend_rand.py
```

After launching the program, follow terminal prompts to input angles for two pendulums, the program will output random numbers and save logs automatically.

2. Command Line Argument Mode

```bash

# Basic usage: Pendulum 1 angle, Pendulum 2 angle
python pend_rand.py 1.05 0.63

# Specify language (cn / en)
python pend_rand.py 1.05 0.63 --lang en

# Quiet mode: only output random number for scripting
python pend_rand.py 1.05 0.63 --lang cn -q

```

Arguments
 
- --lang: Set display language. Options: cn, en

- -q / --quiet: Quiet mode. Print only the final 16-digit random number.

- -h / --help: Show complete help message

You can pass angles directly via command line arguments without interactive input. Language selection and quiet output are supported.

### Test Example

Interactive Example

1. Input angles: 1 2

2. First run output: 2843880150460856

3. Re-run with same input: 9305274825896448

Command Line Examples

```bash

# Specify angles with Chinese UI
python pend_rand.py 1.047 0.628 --lang cn

# Specify angles with English UI
python pend_rand.py 1.047 0.628 --lang en

# Quiet mode (only output random number for shell script)
python pend_rand.py 1.047 0.628 --lang en -q

```

## Core Implementation Principle

1. Chaotic Basis Calculation
Based on Lagrange dynamics equations of undamped double pendulum, Euler numerical iteration runs 200 times to amplify chaotic effects. The mathematical model itself is deterministic; tiny angle disturbance can fully change base entropy.

2. Hardware True Random Fusion
Call Python `secrets` secure random library to read OS hardware entropy  (CPU thermal noise, hardware interrupt timing ), breaking the fixed-output property of pure mathematical models.

3. Entropy Homogenization Processing
Mix double pendulum floating-point state strings with hardware random strings. SHA-256 hash removes data correlation, then modulo operation maps mixed entropy to standard 16-digit decimal numbers.

## Project Advantages and Limitations

### Advantages

1. Dual entropy source combination provides stronger randomness

2. Two startup modes fit different usage scenarios

3. Auto persistent logs for easy result traceability

4. Complete input validation and global exception capture, high fault tolerance

5. Zero third-party dependencies, lightweight and cross-platform compatible

### Limitations

1. Only software simulation of double pendulum mathematical model at present; no physical mechanical pendulum   angle sensor to collect real swing data, not hardware-level TRNG

2. If you remove the `secrets` noise code, identical input angles will generate fixed random strings

## Copyright Notice

by HeYuCheng and Doubao