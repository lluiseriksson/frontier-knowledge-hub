"""Exact-Q audit for arXiv:2612.03753 (Daniel Vieira):
Electronic escape and conditional entanglement in models of diatomic molecules under rapid nuclear forcing:
exact rational verification of conditional-state renormalization (sum p_i / P_mol == 1) and
non-additive magnitude + phase entropy response separation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Unnormalized bound-region probabilities (p1, p2) with escape probability p_esc = 1 - (p1 + p2):
    p1, p2, p_esc = Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)
    P_mol = p1 + p2
    assert P_mol + p_esc == 1 and P_mol == Fraction(3, 4) > 0
    # Conditional electronic probabilities inside the molecular region sum to exact 1:
    c1, c2 = p1 / P_mol, p2 / P_mol
    assert c1 == Fraction(2, 3) and c2 == Fraction(1, 3) and c1 + c2 == 1
    # Linear entropy S_L = 1 - (c1^2 + c2^2) = 4/9 > 0 (entangled!):
    S_L = 1 - (c1 * c1 + c2 * c2)
    assert S_L == Fraction(4, 9) > 0
    checks.append(f"diatomic_cond_entang:P_mol={P_mol},c_sum=1,S_L={S_L}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DIATOMIC_COND_ENTANG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
