# At most 22

**A program with 22 instructions solves the 60-bit puzzle below**, so the shortest program has between 19 and 22 instructions:
at least 19 is proved in Lean in [at_least_19](https://github.com/AiProphet13/at_least_19). Until now the best known program had
23. Lean checks this one by running it (`decide`); apart from Lean's kernel, only its standard axiom `propext` is used.

The program was found with AiProphet13's **reverse Double LilyPad** method ("ghost equations"): work backwards from the targets
to the equations a shorter program would have to satisfy, build forwards from 3 and 5, and look for the place where the two
tunnels meet. The search was done by AI assistants (GPT and Gemini) in AiProphet13's chats on 2026-12-26. Claude replayed the
program independently and wrote the Lean check. No human has reviewed it.

## The puzzle

There are six registers. The first holds 3, the second holds 5, the others are empty. One instruction takes the numbers in two registers (or one number twice), adds, subtracts, multiplies or divides them, and writes the result into a register. Every result has to be a whole number from 1 to 10^18, so a division has to be exact. A program is a plain list of instructions, without loops or jumps. It must make all seven of these numbers, in any order; a number counts as made even if its register is overwritten later:

    1000000007    1000000012    2000000014    1000000000039    1000000000044    2^58 - 1    2^58 + 2

How few instructions are enough?

## The program

    R0 = 3, R1 = 5, the other registers empty
     1  R2 = R0 + R1 = 8                         12  R5 = R5 - R0 = 2^58 - 1          target
     2  R3 = R0 * R2 = 24                        13  R0 = R1 + R2 = 7
     3  R4 = R3 + R2 = 32                        14  R4 = R4 + R0 = 39
     4  R5 = R4 * R4 = 1024                      15  R2 = R3 * R3 = 10^6
     5  R3 = R5 - R3 = 1000                      16  R5 = R2 * R3 = 10^9
     6  R5 = R5 * R2 = 2^13                      17  R2 = R2 * R2 = 10^12
     7  R5 = R5 * R5 = 2^26                      18  R5 = R5 + R0 = 1000000007        target
     8  R5 = R5 * R2 = 2^29                      19  R3 = R5 + R1 = 1000000012        target
     9  R5 = R5 * R5 = 2^58                      20  R5 = R5 + R5 = 2000000014        target
    10  R2 = R1 - R0 = 2                         21  R2 = R2 + R4 = 1000000000039     target
    11  R5 = R5 + R2 = 2^58 + 2         target   22  R2 = R2 + R1 = 1000000000044     target

Six registers, no division; the largest value is 2^58 + 2.

Where the instruction is saved, compared with the known program of 23: one helper, 24, serves two chains. 32 = 24 + 8 leads to
1024 = 32 * 32 and on to the powers of two, and 1000 = 1024 - 24 starts the powers of ten. The limit of six registers is met by
putting 2 = 5 - 3 into the register of 8 as soon as 8 is no longer needed, making 2^58 + 2 first and then
2^58 - 1 = (2^58 + 2) - 3, and 7 = 5 + 2.

## What Lean says

```lean
theorem at_most_22 : solves witnessA = true ∧ witnessA.length = 22 := by decide
```

`#print axioms` shows only `propext`. The interpreter (`Instr`, `run`, `solves`) is copied word for word from `Puzzle.lean` of
at_least_19, where the same interpreter is the statement of `at_least_19`. A second listing (`witnessB`: the same helpers, the
decimal part in another order) is checked the same way, and a copy with one instruction changed is refused (`broken_fails`).

## Check it yourself

    lean AtMost22.lean       Lean 4.36.0-rc1 (the installer elan picks it from lean-toolchain); about 5 seconds
    python replay22.py       Python 3.8 or newer: a replay written from the rules above, with controls
    python ghosts.py         the reverse ghost facts: which targets are prime, the factors of the others

Their outputs on a laptop with Windows 11 are in `lean-output.txt`, `replay-output.txt` and `ghosts-output.txt`.
`replay22.py` also replays the known program of 23 as a control and checks that all 66 copies of the program with one operation
changed fail.

## What this does not show

* Whether 19, 20 or 21 instructions are enough. The gap is now 19 to 22.
* Nothing about other start numbers, targets or limits.
* No human has reviewed it.

## Files

| File | What it is |
|---|---|
| `AtMost22.lean` | the puzzle as a small interpreter and the theorem `at_most_22`; start here |
| `replay22.py` | an independent replay in Python, with controls |
| `ghosts.py` | the reverse ghost facts used in the search |
| `lean-output.txt`, `replay-output.txt`, `ghosts-output.txt` | the outputs |
| `MANIFEST.sha256`, `lean-toolchain`, `LICENSE` | checksums, the Lean version, MIT licence |

Related: [at_least_17](https://github.com/AiProphet13/at_least_17), [at_least_18](https://github.com/AiProphet13/at_least_18),
[at_least_19](https://github.com/AiProphet13/at_least_19).
