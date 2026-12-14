# Enigma I Simulator — Phase 1

A text-based Enigma I simulator in Python 3.10 or newer. It uses only the Python standard library.

## Run

```sh
python enigma.py
```

Enter the three starting rotor windows from left to right, for example `AAA`. Optionally enter space-separated plugboard pairs, for example `AB CD`. Then enter the message. To decrypt, start a new run with the same windows and plugboard pairs, and enter the ciphertext as the message.

## Test

```sh
python -m unittest -v
```

The tests include both handout vectors, rotor validation, double-stepping, punctuation handling, and a round trip from a fresh machine.

## Scope

The machine uses rotors I, II, and III from left to right, reflector B, and fixed ring settings of A. It uppercases English letters A–Z and discards other characters without stepping. The simulator models the letter transformation and does not implement historical message procedures or a Bombe.

## Phase 2

Run both synthetic classroom cases with `python bombe_starter_simplified.py`.
See [PHASE2_REPORT.md](PHASE2_REPORT.md) for the settings, results, timing, and limits.
Run the Phase 2 examples with `python -m doctest bombe_starter_simplified.py`.

The completed Phase 1 code lives in `enigma.py`. The small
`enigma_starter_simplified.py` module keeps the original public tests and the
Phase 2 starter imports working.
