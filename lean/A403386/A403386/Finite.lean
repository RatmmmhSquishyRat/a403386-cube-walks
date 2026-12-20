namespace A403386

set_option maxRecDepth 100000

structure Perm4 where
  a0 : Fin 4
  a1 : Fin 4
  a2 : Fin 4
  a3 : Fin 4
deriving DecidableEq, BEq, Repr

namespace Perm4

def id : Perm4 := ⟨0, 1, 2, 3⟩

def apply (p : Perm4) (i : Fin 4) : Fin 4 :=
  if i = 0 then p.a0
  else if i = 1 then p.a1
  else if i = 2 then p.a2
  else p.a3

/-- `comp p q` is p ∘ q, matching the group product p q in the paper. -/
def comp (p q : Perm4) : Perm4 :=
  ⟨p.apply q.a0, p.apply q.a1, p.apply q.a2, p.apply q.a3⟩

instance : Mul Perm4 := ⟨comp⟩

def inv (p : Perm4) : Perm4 :=
  let pre (j : Fin 4) : Fin 4 :=
    if p.a0 = j then 0
    else if p.a1 = j then 1
    else if p.a2 = j then 2
    else 3
  ⟨pre 0, pre 1, pre 2, pre 3⟩

def aside (p : Perm4) : Bool :=
  p.a0 != p.a1 && p.a0 != p.a2 && p.a0 != p.a3 &&
  p.a1 != p.a2 && p.a1 != p.a3 && p.a2 != p.a3

def addUnique (xs : List Perm4) (x : Perm4) : List Perm4 :=
  if xs.contains x then xs else x :: xs

def invCount (v : List Nat) : Nat :=
  match v with
  | [] => 0
  | x :: xs =>
      xs.foldl (fun acc y => if x > y then acc + 1 else acc) 0 + invCount xs

def even (p : Perm4) : Bool :=
  invCount [p.a0.val, p.a1.val, p.a2.val, p.a3.val] % 2 == 0

end Perm4

def closureStep (gens S : List Perm4) : List Perm4 :=
  (S.flatMap fun x => gens.map fun g => Perm4.comp g x).foldl Perm4.addUnique S

def closureAux (gens : List Perm4) : Nat → List Perm4 → List Perm4
  | 0, S => S
  | n+1, S =>
      let S' := closureStep gens S
      if S'.length = S.length then S else closureAux gens n S'

def closure (gens : List Perm4) : List Perm4 :=
  closureAux gens 50 [Perm4.id]

def rN : Perm4 := ⟨2, 0, 3, 1⟩
def rE : Perm4 := ⟨1, 2, 3, 0⟩
def rS : Perm4 := Perm4.inv rN
def rW : Perm4 := Perm4.inv rE
def dirs : List Perm4 := [rN, rS, rE, rW]
def twoStep : List Perm4 :=
  dirs.flatMap fun a => dirs.map fun b => a * b

def allFuns : List Perm4 :=
  (List.finRange 4).flatMap fun a =>
    (List.finRange 4).flatMap fun b =>
      (List.finRange 4).flatMap fun c =>
        (List.finRange 4).map fun d => ⟨a, b, c, d⟩

def allPerms : List Perm4 := allFuns.filter Perm4.aside
def A4List : List Perm4 := allPerms.filter Perm4.even

def subsetList (xs ys : List Perm4) : Bool := xs.all fun x => ys.contains x

theorem allPerms_length : allPerms.length = 24 := by decide

theorem rN_rE_closure_24 : (closure [rN, rE]).length = 24 := by decide

theorem rN_rE_all_perms :
    (closure [rN, rE]).all Perm4.aside = true := by decide

theorem rN_rE_subset_allPerms :
    subsetList (closure [rN, rE]) allPerms = true := by decide

theorem twoStep_closure_12 : (closure twoStep).length = 12 := by decide

theorem twoStep_identity_count :
    (twoStep.filter (fun x => x = Perm4.id)).length = 4 := by decide

theorem twoStep_all_even :
    (closure twoStep).all Perm4.even = true := by decide

theorem A4List_length : A4List.length = 12 := by decide

theorem twoStep_subset_A4List :
    subsetList (closure twoStep) A4List = true := by decide

/-- A single kernel-checked statement collecting the finite facts used in the paper. -/
theorem finite_group_facts :
    (closure [rN, rE]).length = 24 ∧
    (closure [rN, rE]).all Perm4.aside = true ∧
    subsetList (closure [rN, rE]) allPerms = true ∧
    (closure twoStep).length = 12 ∧
    (twoStep.filter (fun x => x = Perm4.id)).length = 4 ∧
    (closure twoStep).all Perm4.even = true ∧
    subsetList (closure twoStep) A4List = true ∧
    A4List.length = 12 := by
  decide

end A403386
