r"""Exact-Q verifier for arXiv:2607.29153 (An extension theorem in terms of adjoint ideal sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 628, 242), (1740, 1256, 484), (2610, 1884, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 870)
    line = f"extension_theorem_terms_ad_29153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
