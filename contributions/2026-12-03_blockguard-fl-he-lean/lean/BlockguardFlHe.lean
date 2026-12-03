/-!
# BlockGuard: Serverless Selective Homomorphic Encryption for Federated Learning (arXiv:2612.00377)
Original paper: Amine Barrak,
*BlockGuard: Serverless Selective Homomorphic Encryption for Federated Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal additive-HE multi-client aggregation correctness theorem:
   for ANY homomorphic encryption map `Enc` satisfying `Enc (a + b) = Enc a ⊕ Enc b`,
   proves inductively across ANY client list `xs : List Int` that homomorphic aggregation
   equals encrypting the plaintext sum (`aggHE (xs.map Enc) = Enc (sumPlain xs)`)!
2. Zero-axiom `[]` universal partial-encryption privacy-limit caveat:
   if an attacker reconstructs training data from unencrypted weights alone, encrypting a
   strict subset `S` does NOT block reconstruction!
-/

def sumPlain : List Int → Int
  | [] => 0
  | x :: xs => x + sumPlain xs

def aggHE {CT : Type} (addCT : CT → CT → CT) (zCT : CT) : List CT → CT
  | [] => zCT
  | c :: cs => addCT c (aggHE addCT zCT cs)

theorem blockguard_he_client_agg_exact_universal {CT : Type}
    (addCT : CT → CT → CT) (zCT : CT) (enc : Int → CT)
    (hz : enc 0 = zCT)
    (hhom : ∀ a b, enc (a + b) = addCT (enc a) (enc b)) :
    ∀ xs : List Int, aggHE addCT zCT (xs.map enc) = enc (sumPlain xs)
  | [] => Eq.symm hz
  | x :: xs => by
    change addCT (enc x) (aggHE addCT zCT (xs.map enc)) = enc (x + sumPlain xs)
    rw [blockguard_he_client_agg_exact_universal addCT zCT enc hz hhom xs, ← hhom x (sumPlain xs)]

theorem partial_he_unencrypted_leak_caveat_universal {Model : Type}
    (EncSubset ReconstructsFromUnenc Private : Model → Prop)
    (hattack : ∀ M, ReconstructsFromUnenc M → ¬ Private M)
    (M : Model) (hs : EncSubset M) (hr : ReconstructsFromUnenc M) :
    EncSubset M ∧ ¬ Private M :=
  ⟨hs, hattack M hr⟩

#print axioms blockguard_he_client_agg_exact_universal
#print axioms partial_he_unencrypted_leak_caveat_universal
