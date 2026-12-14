# Phase 2 results

The classroom examples use synthetic Enigma I ciphertext, rotor order I–II–III, reflector B, and ring settings fixed at A. The crib is `WETTERVORHERSAGE`.

| Case | Starting windows | Crib offset | Plugboard used for final checking |
|---|---|---:|---|
| A | MCK | 0 | None |
| B | PRA | 0 | AT, EN, RS |

## Case A

The no-self-encryption filter gives offsets 0, 2, 3, 4, 7, 8, 11, and 13. The search tested all 17,576 windows and found only MCK at offset 0. Testing all valid offsets produced no extra matches.

## Case B

E has the highest degree, with 5 edges. For the guided window list AAA, PRA, and ZZZ, there is one partial stop: PRA with the guess E → N. It gives pairs AT, EN, and RS, with B, C, F, H, L, O, and U fixed. The three unchecked edges are at positions 0, 6, and 14. This partial result leaves some letters unknown, so it still needs a full-candidate check.

## Verification and timing

For Case B, treating the three inferred pairs as the only cables yields a full candidate that matches the crib. Both cases decrypt to `WETTERVORHERSAGEFOLGTAMMORGEN`. Re-encrypting each plaintext with its own settings reproduces the corresponding ciphertext.

The two classroom runs together took about 1.33 seconds in the verification run. Timing varies by computer. To reproduce the results, run `python bombe_starter_simplified.py`.

## Reflection

The full-length crib gave a single match in Case A. A short crib gives weaker evidence and can leave several keys. In Case B, a partial stop can leave some edges unchecked, and the search only covers the three supplied windows. Checking the complete ciphertext gives more evidence than checking the crib alone.
