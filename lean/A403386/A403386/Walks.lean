import A403386.Finite

namespace A403386

set_option maxRecDepth 100000
set_option maxHeartbeats 5000000

structure WalkState where
  x : Int
  y : Int
  g : Perm4
deriving DecidableEq, BEq, Repr

def dirSteps : List (Int × Int × Perm4) :=
  [(0, 1, rN), (0, -1, rS), (1, 0, rE), (-1, 0, rW)]

def advance (states : List WalkState) : List WalkState :=
  states.flatMap fun s =>
    dirSteps.map fun (dx, dy, r) =>
      ⟨s.x + dx, s.y + dy, s.g * r⟩

def walkStates : Nat → List WalkState
  | 0 => [⟨0, 0, Perm4.id⟩]
  | n + 1 => advance (walkStates n)

def countA (n : Nat) : Nat :=
  ((walkStates (2 * n)).filter fun s =>
    s.x = 0 ∧ s.y = 0 ∧ s.g = Perm4.id).length

#eval (countA 0, countA 1, countA 2, countA 3, countA 4)

theorem countA_small :
    countA 0 = 1 ∧ countA 1 = 4 ∧ countA 2 = 28 ∧ countA 3 = 232 ∧
    countA 4 = 2108 := by
  decide

end A403386
