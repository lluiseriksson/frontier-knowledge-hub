"""Exact-Q audit for arXiv:2612.02964 (Chunqing Zhong, Tinggui Zhang):
Probabilistic Conversion and Distillation of Block Coherent States under Strictly Block-Incoherent Operations:
exact rational verification of Vidal-type block-coherence conversion probability bound:
P(|psi> -> |phi>) = min_{l=1..k} (E_l(psi) / E_l(phi)) <= 1 where E_l(psi) = sum_{j>=l} p_j^down
are the Ky Fan tail-sum monotones over sorted block probabilities (1 iff majorized: E_l(psi) >= E_l(phi) for all l)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Vidal tail-sum majorization conversion probability on 3-block probability vectors:
    # psi blocks (sorted desc): (1/2, 1/3, 1/6) -> tails E = (1, 1/2, 1/6)
    # phi target (maximally block coherent): (1/3, 1/3, 1/3) -> tails E = (1, 2/3, 1/3)
    # Exact optimal probabilistic distillation rate = min(1/1, (1/2)/(2/3), (1/6)/(1/3)) = min(1, 3/4, 1/2) = 1/2!
    psi = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    phi = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    E_psi = [sum(psi[l:]) for l in range(3)]
    E_phi = [sum(phi[l:]) for l in range(3)]
    ratios = [a / b for a, b in zip(E_psi, E_phi)]
    p_opt = min(ratios)
    assert E_psi == [Fraction(1), Fraction(1, 2), Fraction(1, 6)]
    assert E_phi == [Fraction(1), Fraction(2, 3), Fraction(1, 3)]
    assert p_opt == Fraction(1, 2) and Fraction(0) < p_opt < Fraction(1)
    # Deterministic conversion (p_opt == 1) when psi is maximally coherent (1/3,1/3,1/3) -> phi = (1/2,1/3,1/6):
    ratios_det = [b / a for a, b in zip(E_psi, E_phi)]
    assert min(Fraction(1), min(ratios_det)) == Fraction(1)
    checks.append("block_coh_distill:vidal_p_opt=1/2,det_reverse=1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BLOCK_COH_DISTILL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
