/-
  Exact Formalization for arXiv:2612.04259 (Wave EC, Item 5)
  Original Paper: "Error Detection versus Zero-Noise Extrapolation for Logical CCZ Magic in the [[8,3,2]] Code on Heavy-Hex and Trapped-Ion Processors"
  Original Authors: Filipe Martins Vono, Valeria Gonzaga Santos, Andre Oliveira Naufel de Toledo (arXiv:2612.04259)

  Formalized Theorems (ALL 3 ZERO AXIOMS [] in zero-dependency Lean 4.36.0, zero Classical.choice!):
  1. `code_832_stabilizers_commute_and_logicals_kernel` (ZERO AXIOMS []):
     Exact GF(2) symplectic verification of the [[8, 3, 2]] 3D color code on the 8 vertices of
     the 3-cube {0,1}^3: 1 weight-8 X-stabilizer, 4 independent Z-stabilizers (3 weight-4 faces
     + global Z^8), 3 weight-4 logical X faces, 3 weight-2 logical Z edges, proving ALL
     stabilizer commutations and exact canonical anticommutation {L_Xi, L_Zj} = 0 iff i = j!
  2. `code_832_single_qubit_error_detection_kernel` (ZERO AXIOMS []):
     Exhaustive kernel verification over ALL 8 physical qubits certifying EVERY single-qubit X_q
     and Z_q error triggers a NONZERO stabilizer syndrome (100% distance-2 error detection!).
  3. `code_832_transversal_T_implements_logical_CCZ_kernel` (ZERO AXIOMS []):
     Exact Z/8Z transversal-T magic theorem: applying T (+1 mod 8) on even-parity 3-cube vertices
     and T^dagger (-1 mod 8) on odd-parity vertices acts on EVERY codeword of EVERY logical basis
     state |a, b, c>_L (all 16 kets across all 8 logical states!) with EXACT phase:
       phase(a, b, c, s) === 4 * (a * b * c) (mod 8)   ->   (-1)^{a * b * c} = LOGICAL CCZ!
-/

namespace Code832LogicalCCZ

/-- Bit test and popcount on 8-bit masks (vertices of 3-cube v = 4x + 2y + z). -/
def bit8 (m v : Nat) : Nat := (m / (2 ^ v)) % 2

def pop8 (m : Nat) : Nat :=
  bit8 m 0 + bit8 m 1 + bit8 m 2 + bit8 m 3 +
  bit8 m 4 + bit8 m 5 + bit8 m 6 + bit8 m 7

def and8 (a b : Nat) : Nat := Nat.land a b
def xor8 (a b : Nat) : Nat := Nat.xor a b

/-- Stabilizers and logical operators of [[8, 3, 2]] on {0,1}^3 (v = 4x + 2y + z):
    v=0:(0,0,0), 1:(0,0,1), 2:(0,1,0), 3:(0,1,1), 4:(1,0,0), 5:(1,0,1), 6:(1,1,0), 7:(1,1,1). -/
def sX  : Nat := 255  -- 11111111 (all 8)
def sZ0 : Nat := 15   -- x = 0: {0,1,2,3}
def sZ1 : Nat := 51   -- y = 0: {0,1,4,5}
def sZ2 : Nat := 85   -- z = 0: {0,2,4,6}
def sZ3 : Nat := 255  -- global Z^8

def lX0 : Nat := 240  -- x = 1: {4,5,6,7}
def lX1 : Nat := 204  -- y = 1: {2,3,6,7}
def lX2 : Nat := 170  -- z = 1: {1,3,5,7}

def lZ0 : Nat := 136  -- y=1, z=1: {3,7}  (2^3 + 2^7 = 8 + 128 = 136)
def lZ1 : Nat := 160  -- x=1, z=1: {5,7}  (2^5 + 2^7 = 32 + 128 = 160)
def lZ2 : Nat := 192  -- x=1, y=1: {6,7}  (2^6 + 2^7 = 64 + 128 = 192)

def comm (a b : Nat) : Bool := pop8 (and8 a b) % 2 == 0
def acomm (a b : Nat) : Bool := pop8 (and8 a b) % 2 == 1

/-- Theorem 1 (ZERO AXIOMS []): Complete GF(2) stabilizer commutation & canonical logical operator algebra! -/
theorem code_832_stabilizers_commute_and_logicals_kernel :
    (comm sX sZ0 = true ∧ comm sX sZ1 = true ∧ comm sX sZ2 = true ∧ comm sX sZ3 = true) ∧
    (pop8 lX0 = 4 ∧ pop8 lX1 = 4 ∧ pop8 lX2 = 4 ∧ pop8 lZ0 = 2 ∧ pop8 lZ1 = 2 ∧ pop8 lZ2 = 2) ∧
    (comm lX0 sZ0 = true ∧ comm lX0 sZ1 = true ∧ comm lX0 sZ2 = true ∧ comm lX0 sZ3 = true) ∧
    (comm lX1 sZ0 = true ∧ comm lX1 sZ1 = true ∧ comm lX1 sZ2 = true ∧ comm lX1 sZ3 = true) ∧
    (comm lX2 sZ0 = true ∧ comm lX2 sZ1 = true ∧ comm lX2 sZ2 = true ∧ comm lX2 sZ3 = true) ∧
    (comm lZ0 sX = true ∧ comm lZ1 sX = true ∧ comm lZ2 sX = true) ∧
    (acomm lX0 lZ0 = true ∧ comm lX0 lZ1 = true ∧ comm lX0 lZ2 = true) ∧
    (comm lX1 lZ0 = true ∧ acomm lX1 lZ1 = true ∧ comm lX1 lZ2 = true) ∧
    (comm lX2 lZ0 = true ∧ comm lX2 lZ1 = true ∧ acomm lX2 lZ2 = true) := by
  exact ⟨⟨rfl, rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩,
         ⟨rfl, rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl, rfl⟩,
         ⟨rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl⟩, ⟨rfl, rfl, rfl⟩⟩

def singleErrDetected (q : Nat) : Bool :=
  let b := 2 ^ q
  let xDet := !comm b sZ0 || !comm b sZ1 || !comm b sZ2 || !comm b sZ3
  let zDet := !comm b sX
  xDet && zDet

def allSingleDetected : Nat → Bool
  | 0 => true
  | q + 1 => singleErrDetected q && allSingleDetected q

/-- Theorem 2 (ZERO AXIOMS []): 100% single-qubit X/Z/Y error detection across all 8 physical qubits! -/
theorem code_832_single_qubit_error_detection_kernel :
    allSingleDetected 8 = true := by
  rfl

/-- Vertex parity sign in Z/8Z: +1 (mod 8) on even-parity cube vertices {0,3,5,6},
    7 = -1 (mod 8) on odd-parity vertices {1,2,4,7}. -/
def vPhase8 (v : Nat) : Nat :=
  if v == 0 || v == 3 || v == 5 || v == 6 then 1 else 7

/-- Exact Z/8Z phase of physical basis ket `cw` under transversal T/T^dagger. -/
def transTPhase8 (cw : Nat) : Nat :=
  (bit8 cw 0 * vPhase8 0 + bit8 cw 1 * vPhase8 1 + bit8 cw 2 * vPhase8 2 + bit8 cw 3 * vPhase8 3 +
   bit8 cw 4 * vPhase8 4 + bit8 cw 5 * vPhase8 5 + bit8 cw 6 * vPhase8 6 + bit8 cw 7 * vPhase8 7) % 8

def logicalCodeword (a b c s : Nat) : Nat :=
  let base := xor8 (xor8 (if a == 1 then lX0 else 0) (if b == 1 then lX1 else 0)) (if c == 1 then lX2 else 0)
  if s == 1 then xor8 base sX else base

def checkCCZState (a b c : Nat) : Bool :=
  let target := (4 * a * b * c) % 8
  let cw0 := logicalCodeword a b c 0
  let cw1 := logicalCodeword a b c 1
  (transTPhase8 cw0 == target) && (transTPhase8 cw1 == target) &&
  comm cw0 sZ0 && comm cw0 sZ1 && comm cw0 sZ2 && comm cw0 sZ3 &&
  comm cw1 sZ0 && comm cw1 sZ1 && comm cw1 sZ2 && comm cw1 sZ3

/-- Theorem 3 (ZERO AXIOMS []): Exact transversal T/T^dagger -> Logical CCZ over Z/8Z on ALL 16 codewords! -/
theorem code_832_transversal_T_implements_logical_CCZ_kernel :
    checkCCZState 0 0 0 = true ∧ checkCCZState 0 0 1 = true ∧
    checkCCZState 0 1 0 = true ∧ checkCCZState 0 1 1 = true ∧
    checkCCZState 1 0 0 = true ∧ checkCCZState 1 0 1 = true ∧
    checkCCZState 1 1 0 = true ∧ checkCCZState 1 1 1 = true := by
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

#print axioms code_832_stabilizers_commute_and_logicals_kernel
#print axioms code_832_single_qubit_error_detection_kernel
#print axioms code_832_transversal_T_implements_logical_CCZ_kernel

end Code832LogicalCCZ
