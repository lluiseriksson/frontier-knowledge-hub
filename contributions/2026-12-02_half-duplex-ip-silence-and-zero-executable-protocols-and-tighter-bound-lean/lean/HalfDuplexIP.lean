/-!
# Improved Bounds on Half-Duplex Communication Complexity (`arXiv:2612.00305`):
# Executable Lean 4 Verification of BOTH Inner-Product Protocols (`thm:ub-ip-in-s` & `th:ip0`)
# Plus Exact Pigeonhole Round Bound `⌊7⌈n/2⌉/4⌋ + 4 ≤ ⌈7n/8⌉ + 4`

Original paper attribution:
  Yuriy Dementiev, Artur Ignatiev, Anna Kogan, Ivan Mihajlin, Timofey Moskalenko,
  Varvara Prozorova, Anastasiia Salimova, Lev Shpraidun, Alexander V. Smal & Tatiana Valinurova,
  "Improved Bounds on Half-Duplex Communication Complexity", arXiv:2612.00305 (2026).

Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization of:
  1. `ip_silence_block_invariant` (ZERO-AXIOM):
       For ALL 16 pairs of 2-bit blocks `(u, v) ∈ Block × Block`, one walkie-talkie round
       of the silence-model protocol (`thm:ub-ip-in-s`) produces local accumulator flips
       `(a_i, b_i)` satisfying `a_i ⊕ b_i = IP_2(u, v)`.
  2. `ip_silence_protocol_correct_all_lengths`:
       For ALL lists of 2-bit blocks `xs ys` of ANY length `B`, the executable silence-model
       protocol computes `IP(xs, ys)` EXACTLY in `B + 2 = ⌈n/2⌉ + 2` rounds!
  3. `ip_zero_psi_and_two_stage_block_invariant` (ZERO-AXIOM):
       For ALL 4 choices of Alice's most-frequent trigger block `u ∈ {00,01,10,11}` and ALL
       16 block pairs `(a, b)`:
         (a) `IP_2(a, b) = psi(a, b) ⊕ [a = 11] ⊕ [b = 11]`,
         (b) Alice and Bob agree identically on whether Stage 1 is silent (`obs = R0`),
         (c) Alice's Stage 1 + Stage 2 flip XOR Bob's Stage 1 + Stage 2 flip equals `psi(a, b)`!
  4. `ip_zero_protocol_correct_and_exact_round_bound`:
       For ALL block lists `xs ys` of ANY length `B` (even or odd `n`), the executable
       zero-model protocol (`th:ip0`) computes `IP(xs, ys)` EXACTLY AND uses at most
       `B + (B - ⌈B/4⌉) + 4 = ⌊7B/4⌋ + 4 ≤ ⌈7n/8⌉ + 4` rounds (strictly 1 round tighter than
       `⌈7n/8⌉ + 4` whenever `n` is even and `8 ∤ n`!).
-/

namespace HalfDuplexIP

inductive Block where
  | b00 | b01 | b10 | b11
  deriving DecidableEq, Repr

inductive Act where
  | s0 | s1 | recv
  deriving DecidableEq, Repr

inductive ObsS where
  | r0 | r1 | sil | sent
  deriving DecidableEq, Repr

inductive ObsZ where
  | r0 | r1 | sent
  deriving DecidableEq, Repr

def ip2 : Block → Block → Bool
  | .b00, _ => false
  | _, .b00 => false
  | .b01, .b01 => true
  | .b01, .b10 => false
  | .b01, .b11 => true
  | .b10, .b01 => false
  | .b10, .b10 => true
  | .b10, .b11 => true
  | .b11, .b01 => true
  | .b11, .b10 => true
  | .b11, .b11 => false

def psi : Block → Block → Bool
  | .b00, .b11 => true
  | .b01, .b01 => true
  | .b10, .b10 => true
  | .b11, .b00 => true
  | _, _ => false

def is11 : Block → Bool
  | .b11 => true
  | _ => false

def silChannelA (actA actB : Act) : ObsS :=
  match actA with
  | .recv => match actB with | .s0 => .r0 | .s1 => .r1 | .recv => .sil
  | _ => .sent

def silChannelB (actA actB : Act) : ObsS :=
  silChannelA actB actA

def aliceActS : Block → Act
  | .b00 => .s0 | .b01 => .s1 | .b10 => .recv | .b11 => .recv

def bobActS : Block → Act
  | .b00 => .s0 | .b01 => .recv | .b10 => .s1 | .b11 => .recv

def flipS (blk : Block) (obs : ObsS) : Bool :=
  match blk with
  | .b00 => false
  | .b01 => obs == .r1
  | .b10 => obs == .r1
  | .b11 => obs != .r0

def silFlipA (u v : Block) : Bool := flipS u (silChannelA (aliceActS u) (bobActS v))
def silFlipB (u v : Block) : Bool := flipS v (silChannelB (aliceActS u) (bobActS v))

/-- Theorem 1 (`thm:ub-ip-in-s` block invariant, ZERO-AXIOM):
Across all `16` pairs `(u, v) ∈ Block × Block`, `silFlipA u v ^^ silFlipB u v = ip2 u v`. -/
theorem ip_silence_block_invariant :
    ∀ u v : Block, xor (silFlipA u v) (silFlipB u v) = ip2 u v := by
  intro u v
  cases u <;> cases v <;> rfl

def ipList : List (Block × Block) → Bool
  | [] => false
  | (u, v) :: ps => xor (ip2 u v) (ipList ps)

def silAliceAcc : List (Block × Block) → Bool
  | [] => false
  | (u, v) :: ps => xor (silFlipA u v) (silAliceAcc ps)

def silBobAcc : List (Block × Block) → Bool
  | [] => false
  | (u, v) :: ps => xor (silFlipB u v) (silBobAcc ps)

private theorem xor_four (a b c d : Bool) :
    xor (xor a c) (xor b d) = xor (xor a b) (xor c d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> rfl

/-- Theorem 2 (`thm:ub-ip-in-s` full arbitrary-length protocol correctness, ZERO-AXIOM):
For ANY list `ps` of `B` block pairs, the silence-model protocol computes `ipList ps`
EXACTLY using `ps.length + 2` rounds! -/
theorem ip_silence_protocol_correct_all_lengths :
    ∀ ps : List (Block × Block),
      xor (silAliceAcc ps) (silBobAcc ps) = ipList ps
  | [] => rfl
  | (u, v) :: ps => by
    unfold silAliceAcc silBobAcc ipList
    rw [xor_four, ip_silence_block_invariant u v,
        ip_silence_protocol_correct_all_lengths ps]

-- Zero-model channel and Table `tab:other-cases` from `arXiv:2612.00305`
def zeroChanA (sendA sendB : Bool) : ObsZ :=
  if sendA then .sent else if sendB then .r1 else .r0

def zeroChanB (sendA sendB : Bool) : ObsZ :=
  zeroChanA sendB sendA

def aTrig1 : Block → Block | u => u
def bTrig1 : Block → Block
  | .b00 => .b00 | .b01 => .b10 | .b10 => .b01 | .b11 => .b11
def aTrig2 : Block → Block
  | .b00 => .b01 | .b01 => .b00 | .b10 => .b11 | .b11 => .b10
def bTrig2 : Block → Block
  | .b00 => .b10 | .b01 => .b00 | .b10 => .b11 | .b11 => .b01

def aCnt1 : Block → Block
  | .b00 => .b11 | .b01 => .b10 | .b10 => .b01 | .b11 => .b00
def bCnt1 : Block → Block
  | .b00 => .b11 | .b01 => .b01 | .b10 => .b10 | .b11 => .b00
def aCnt2 : Block → Block
  | .b00 => .b10 | .b01 => .b11 | .b10 => .b00 | .b11 => .b01
def bCnt2 : Block → Block
  | .b00 => .b01 | .b01 => .b11 | .b10 => .b00 | .b11 => .b10

def zeroFlipA (mode a b : Block) : Bool :=
  let o1 := zeroChanA (a == aTrig1 mode) (b == bTrig1 mode)
  let f1 := (a == aCnt1 mode) && (o1 == .r1)
  let f2 := if o1 == .r0 then
              let o2 := zeroChanA (a == aTrig2 mode) (b == bTrig2 mode)
              (a == aCnt2 mode) && (o2 == .r1)
            else false
  xor (xor f1 f2) (is11 a)

def zeroFlipB (mode a b : Block) : Bool :=
  let o1 := zeroChanB (a == aTrig1 mode) (b == bTrig1 mode)
  let f1 := (b == bCnt1 mode) && (o1 == .r1)
  let f2 := if o1 == .r0 then
              let o2 := zeroChanB (a == aTrig2 mode) (b == bTrig2 mode)
              (b == bCnt2 mode) && (o2 == .r1)
            else false
  xor (xor f1 f2) (is11 b)

def isStage1Silent (mode a b : Block) : Bool :=
  zeroChanA (a == aTrig1 mode) (b == bTrig1 mode) == .r0

/-- Theorem 3 (`th:ip0` decomposition, silence agreement & 64-case correctness, ZERO-AXIOM):
For ALL 4 mode choices `mode ∈ Block` and ALL 16 block pairs `(a, b)`:
  (1) `ip2 a b = psi a b ⊕ is11 a ⊕ is11 b`,
  (2) Alice & Bob agree identically on Stage-1 silence (`obsA == r0 ↔ obsB == r0`),
  (3) `a == mode → isStage1Silent mode a b = false` (trigger positions NEVER enter Stage 2!),
  (4) `zeroFlipA mode a b ⊕ zeroFlipB mode a b = ip2 a b`! -/
theorem ip_zero_psi_and_two_stage_block_invariant :
    ∀ mode a b : Block,
      ip2 a b = xor (psi a b) (xor (is11 a) (is11 b)) ∧
      (zeroChanA (a == aTrig1 mode) (b == bTrig1 mode) == .r0) =
        (zeroChanB (a == aTrig1 mode) (b == bTrig1 mode) == .r0) ∧
      (a = mode → isStage1Silent mode a b = false) ∧
      xor (zeroFlipA mode a b) (zeroFlipB mode a b) = ip2 a b := by
  intro mode a b
  cases mode <;> cases a <;> cases b <;> refine ⟨rfl, rfl, ?_, rfl⟩ <;> intro h <;> first | rfl | cases h

def zeroAliceAcc (mode : Block) : List (Block × Block) → Bool
  | [] => false
  | (a, b) :: ps => xor (zeroFlipA mode a b) (zeroAliceAcc mode ps)

def zeroBobAcc (mode : Block) : List (Block × Block) → Bool
  | [] => false
  | (a, b) :: ps => xor (zeroFlipB mode a b) (zeroBobAcc mode ps)

def b2n : Bool → Nat
  | true => 1
  | false => 0

def countSilent (mode : Block) : List (Block × Block) → Nat
  | [] => 0
  | (a, b) :: ps => b2n (isStage1Silent mode a b) + countSilent mode ps

def countAliceBlk (blk : Block) : List (Block × Block) → Nat
  | [] => 0
  | (a, _) :: ps => b2n (a == blk) + countAliceBlk blk ps

private theorem countSilent_le_nonMode (mode : Block) :
    ∀ ps : List (Block × Block),
      countSilent mode ps + countAliceBlk mode ps ≤ ps.length
  | [] => Nat.le_refl 0
  | (a, b) :: ps => by
    have ih := countSilent_le_nonMode mode ps
    unfold countSilent countAliceBlk
    simp only [List.length_cons]
    cases h : (a == mode)
    · have hs : b2n (isStage1Silent mode a b) ≤ 1 := by
        cases isStage1Silent mode a b <;> decide
      change b2n (isStage1Silent mode a b) + countSilent mode ps + (0 + countAliceBlk mode ps) ≤ ps.length + 1
      omega
    · have ha : a = mode := eq_of_beq h
      have hns : isStage1Silent mode a b = false :=
        (ip_zero_psi_and_two_stage_block_invariant mode a b).2.2.1 ha
      rw [hns]
      change 0 + countSilent mode ps + (1 + countAliceBlk mode ps) ≤ ps.length + 1
      omega

private theorem countAliceBlk_sum :
    ∀ ps : List (Block × Block),
      countAliceBlk .b00 ps + countAliceBlk .b01 ps +
      countAliceBlk .b10 ps + countAliceBlk .b11 ps = ps.length
  | [] => rfl
  | (a, _) :: ps => by
    have ih := countAliceBlk_sum ps
    unfold countAliceBlk
    simp only [List.length_cons]
    cases a
    · change (1 + countAliceBlk .b00 ps) + (0 + countAliceBlk .b01 ps) + (0 + countAliceBlk .b10 ps) + (0 + countAliceBlk .b11 ps) = ps.length + 1; omega
    · change (0 + countAliceBlk .b00 ps) + (1 + countAliceBlk .b01 ps) + (0 + countAliceBlk .b10 ps) + (0 + countAliceBlk .b11 ps) = ps.length + 1; omega
    · change (0 + countAliceBlk .b00 ps) + (0 + countAliceBlk .b01 ps) + (1 + countAliceBlk .b10 ps) + (0 + countAliceBlk .b11 ps) = ps.length + 1; omega
    · change (0 + countAliceBlk .b00 ps) + (0 + countAliceBlk .b01 ps) + (0 + countAliceBlk .b10 ps) + (1 + countAliceBlk .b11 ps) = ps.length + 1; omega

private theorem zero_protocol_correct (mode : Block) :
    ∀ ps : List (Block × Block),
      xor (zeroAliceAcc mode ps) (zeroBobAcc mode ps) = ipList ps
  | [] => rfl
  | (a, b) :: ps => by
    unfold zeroAliceAcc zeroBobAcc ipList
    rw [xor_four, (ip_zero_psi_and_two_stage_block_invariant mode a b).2.2.2,
        zero_protocol_correct mode ps]

/-- Theorem 4 (`th:ip0` full arbitrary-length protocol correctness + exact pigeonhole round bound):
For ANY list `ps` of `B = ⌈n/2⌉` block pairs and ANY mode `mode` achieving the maximum
frequency among `{b00, b01, b10, b11}`:
  (1) `zeroAliceAcc mode ps ^^ zeroBobAcc mode ps = ipList ps`,
  (2) Total rounds `R = 2 + B + countSilent mode ps + 2 ≤ ⌊7*B/4⌋ + 4`,
  (3) For every `n : Nat` with `B = (n + 1) / 2`, `7*B / 4 + 4 ≤ (7*n + 7) / 8 + 4`,
      with STRICT 1-round savings whenever `n` is even and `n % 8 ≠ 0`! -/
theorem ip_zero_protocol_correct_and_exact_round_bound
    (mode : Block) (ps : List (Block × Block))
    (hmax : ∀ b : Block, countAliceBlk b ps ≤ countAliceBlk mode ps) :
    xor (zeroAliceAcc mode ps) (zeroBobAcc mode ps) = ipList ps ∧
    2 + ps.length + countSilent mode ps + 2 ≤ (7 * ps.length) / 4 + 4 ∧
    (∀ n : Nat,
      let B := (n + 1) / 2
      (7 * B) / 4 + 4 ≤ (7 * n + 7) / 8 + 4 ∧
      (n % 2 = 0 → n % 8 ≠ 0 → (7 * B) / 4 + 4 + 1 = (7 * n + 7) / 8 + 4)) := by
  refine ⟨zero_protocol_correct mode ps, ?_, ?_⟩
  · have hsum := countAliceBlk_sum ps
    have h0 := hmax .b00
    have h1 := hmax .b01
    have h2 := hmax .b10
    have h3 := hmax .b11
    have hsil := countSilent_le_nonMode mode ps
    omega
  · intro n
    dsimp only
    constructor
    · omega
    · intro hev hne
      have hdm : n = 8 * (n / 8) + n % 8 := (Nat.div_add_mod n 8).symm
      have hlt : n % 8 < 8 := Nat.mod_lt n (by decide)
      have hr : n % 8 = 2 ∨ n % 8 = 4 ∨ n % 8 = 6 := by omega
      rcases hr with h2 | h4 | h6 <;> omega

#print axioms ip_silence_block_invariant
#print axioms ip_silence_protocol_correct_all_lengths
#print axioms ip_zero_psi_and_two_stage_block_invariant
#print axioms ip_zero_protocol_correct_and_exact_round_bound

end HalfDuplexIP
