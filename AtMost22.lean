/-
A program with 22 instructions for the 60-bit puzzle (see README.md).

The puzzle part (`Instr` to `solves`) is copied word for word from `Puzzle.lean` of the repository at_least_19, so
this file needs no other file.  The program was found on 2026-12-26 with AiProphet13's reverse Double LilyPad
("ghost equations") method, by AI assistants (GPT and Gemini) in AiProphet13's chats; Claude replayed it and wrote
this check.
-/
namespace Puzzle22

/-! ## The puzzle (unchanged from Puzzle.lean) -/

/-- The instruction `register k := register i  op  register j`. -/
structure Instr where
  op : Char
  i : Fin 6
  j : Fin 6
  k : Fin 6

/-- Six registers.  `none` is an empty register. -/
abbrev Registers := Fin 6 → Option Nat

/-- Register 0 holds 3, register 1 holds 5, the others are empty. -/
def start : Registers := fun r => if r = 0 then some 3 else if r = 1 then some 5 else none

/-- What one operation gives.  0 stands for "not allowed": a difference that is not positive, a
quotient that is not exact, an unknown operation. -/
def value (op : Char) (a b : Nat) : Nat :=
  if op = '+' then a + b
  else if op = '-' then a - b
  else if op = '*' then a * b
  else if op = '/' ∧ b ≠ 0 ∧ a % b = 0 then a / b
  else 0

/-- Every number has to be from 1 to 10^18; anything else is forbidden (`none`). -/
def result (op : Char) (a b : Nat) : Option Nat :=
  if 1 ≤ value op a b ∧ value op a b ≤ 1000000000000000000 then some (value op a b) else none

/-- Run a program: the list of all numbers it makes, or `none` if an instruction is forbidden or
reads an empty register. -/
def run : List Instr → Registers → Option (List Nat)
  | [], _ => some []
  | c :: p, r =>
    match r c.i, r c.j with
    | some a, some b =>
      match result c.op a b with
      | some v =>
        match run p (fun x => if x = c.k then some v else r x) with
        | some made => some (v :: made)
        | none => none
      | none => none
    | _, _ => none

/-- The last two are 2^58 - 1 and 2^58 + 2. -/
def targets : List Nat :=
  [1000000007, 1000000012, 2000000014, 1000000000039, 1000000000044,
   288230376151711743, 288230376151711746]

/-- The program makes all seven targets. -/
def solves (p : List Instr) : Bool :=
  match run p start with
  | some made => targets.all fun t => made.contains t
  | none => false

/-! ## Two programs with 22 instructions -/

/-- 8, 24, 32, 1024, 1000; 2^13, 2^26, 2^29, 2^58; 2, the two targets near 2^58; 7, 39; 10^6, 10^9,
10^12; the five other targets. -/
def witnessA : List Instr :=
  [⟨'+', 0, 1, 2⟩, ⟨'*', 0, 2, 3⟩, ⟨'+', 3, 2, 4⟩, ⟨'*', 4, 4, 5⟩, ⟨'-', 5, 3, 3⟩, ⟨'*', 5, 2, 5⟩,
   ⟨'*', 5, 5, 5⟩, ⟨'*', 5, 2, 5⟩, ⟨'*', 5, 5, 5⟩, ⟨'-', 1, 0, 2⟩, ⟨'+', 5, 2, 5⟩, ⟨'-', 5, 0, 5⟩,
   ⟨'+', 1, 2, 0⟩, ⟨'+', 4, 0, 4⟩, ⟨'*', 3, 3, 2⟩, ⟨'*', 2, 3, 5⟩, ⟨'*', 2, 2, 2⟩, ⟨'+', 5, 0, 5⟩,
   ⟨'+', 5, 1, 3⟩, ⟨'+', 5, 5, 5⟩, ⟨'+', 2, 4, 2⟩, ⟨'+', 2, 1, 2⟩]

/-- The same helpers, the decimal part in another order. -/
def witnessB : List Instr :=
  [⟨'+', 0, 1, 2⟩, ⟨'*', 0, 2, 3⟩, ⟨'+', 3, 2, 4⟩, ⟨'*', 4, 4, 5⟩, ⟨'-', 5, 3, 3⟩, ⟨'*', 5, 2, 5⟩,
   ⟨'*', 5, 5, 5⟩, ⟨'*', 5, 2, 5⟩, ⟨'*', 5, 5, 5⟩, ⟨'-', 1, 0, 2⟩, ⟨'+', 5, 2, 5⟩, ⟨'-', 5, 0, 5⟩,
   ⟨'+', 1, 2, 0⟩, ⟨'+', 4, 0, 4⟩, ⟨'*', 3, 3, 5⟩, ⟨'*', 5, 3, 3⟩, ⟨'+', 3, 0, 3⟩, ⟨'+', 3, 1, 0⟩,
   ⟨'+', 3, 3, 3⟩, ⟨'*', 5, 5, 5⟩, ⟨'+', 5, 4, 5⟩, ⟨'+', 5, 1, 5⟩]

/-- **22 instructions are enough.** -/
theorem at_most_22 : solves witnessA = true ∧ witnessA.length = 22 := by decide

theorem at_most_22_b : solves witnessB = true ∧ witnessB.length = 22 := by decide

/-- A control: witness A with one instruction changed (32 + 2 instead of 32 + 7) does not make all
targets, and Lean says so. -/
def brokenA : List Instr := witnessA.set 13 ⟨'+', 4, 2, 4⟩

theorem broken_fails : solves brokenA = false := by decide

end Puzzle22

#print axioms Puzzle22.at_most_22
#print axioms Puzzle22.at_most_22_b
#print axioms Puzzle22.broken_fails
