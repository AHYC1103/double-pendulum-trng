# Double Pendulum TRNG: Chaotic Hybrid True Random Number Generator

## 中文版README文档
## Chinese README Document
[README.md](README-CN.md)

# double-pendulum-trng
Double-pendulum-based chaotic hybrid true 16-digit random number generator implemented using Python's standard library.

## Project Introduction
This tool uses the double pendulum chaotic dynamics model as the primary entropy source and incorporates operating system hardware entropy to produce fixed 16-digit decimal random numbers.

Key characteristics:
- Chaotic behavior: Very small differences in the initial angles of the two pendulums lead to large trajectory divergences after about 200 iterations, which amplifies unpredictability.
- Hybrid true randomness: System-level hardware entropy is mixed with the chaotic simulation. Identical input angles will produce different outputs on separate runs, avoiding determinism inherent to purely mathematical models.
- No third-party dependencies: Implemented solely with Python's built-in standard library; compatible with Windows, Linux, macOS, and Termux.
- Two operation modes: interactive input and command-line argument mode are both supported.
- Automatic logging: Input angles and generated results are saved to a local log file for traceability.

## Glossary
1. `double-pendulum`: The double pendulum physical model used as the project's core chaotic system.
2. `TRNG`: True Random Number Generator.
3. `pend_rand.py`: Main program file. `pend` = pendulum, `rand` = random.

## Environment Dependencies
1. Python 3.6 or higher
2. Built-in modules: `math`, `hashlib`, `secrets`, `sys`

## Usage

1. Interactive Mode

```bash
python pend_rand.py
```

After launching, follow the terminal prompts to enter the two pendulum angles. The program prints the generated random number and saves input and output to the log file automatically.

2. Command-Line Argument Mode

```bash
# Basic usage: <pendulum1_angle> <pendulum2_angle>
python pend_rand.py 1.05 0.63

# Specify language (cn / en)
python pend_rand.py 1.05 0.63 --lang en

# Quiet mode: print only the final 16-digit random number (suitable for scripting)
python pend_rand.py 1.05 0.63 --lang cn -q
```

Arguments

- `--lang`: Set display language. Options: `cn`, `en`.
- `-q` / `--quiet`: Quiet mode. Print only the final 16-digit random number.
- `-h` / `--help`: Show complete help message.

You can pass angles directly via command line arguments; language selection and quiet output are supported.

### Test Example

Interactive example:
1. Input angles: `1 2`
2. First run output: `2843880150460856`
3. Re-run with same input: `9305274825896448`

Command-line examples:

```bash
# Specify angles with Chinese UI
python pend_rand.py 1.047 0.628 --lang cn

# Specify angles with English UI
python pend_rand.py 1.047 0.628 --lang en

# Quiet mode (only output the random number for shell scripting)
python pend_rand.py 1.047 0.628 --lang en -q
```

## Core Implementation Principle

1. Chaotic simulation

The program simulates an ideal (undamped) double pendulum using Lagrangian dynamics and applies an Euler-type numerical integrator. The simulation runs for 200 iterations to amplify chaotic divergence. The mathematical model itself is deterministic, so the chaotic sensitivity to initial conditions is used to produce varied floating-point states.

2. Hardware entropy fusion

The program uses Python's `secrets` module to obtain OS-provided entropy (e.g., thermal noise, interrupt timing) and mixes this with the simulated double pendulum state to break determinism.

3. Entropy homogenization and mapping

Floating-point state representations from the simulation are combined with hardware random bytes, then hashed with SHA-256 to remove correlations. The resulting digest is mapped to a 16-digit decimal value via modulo operations.

## Project Advantages and Limitations

### Advantages
1. Combination of chaotic simulation and system entropy provides stronger randomness than either source alone.
2. Two startup modes support different usage scenarios.
3. Automatic persistent logs facilitate traceability of inputs and outputs.
4. Comprehensive input validation and global exception handling improve robustness.
5. Zero third-party dependencies; lightweight and cross-platform.

### Limitations
1. The project currently uses a software simulation of the double pendulum; it does not use physical sensors to collect real mechanical swing data and therefore is not a hardware-level TRNG by itself.
2. If the `secrets`-based noise is removed, identical input angles will produce deterministic, repeatable outputs.

## Copyright Notice

by HeYuCheng and Doubao
