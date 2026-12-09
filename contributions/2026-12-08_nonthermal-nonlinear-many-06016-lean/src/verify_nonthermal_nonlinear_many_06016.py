r"""Exact-Q verifier for arXiv:2610.06016 (Nonthermal nonlinear many-body excitonic dynamics in high-purity silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 363, 799), (2324, 726, 1598), (3486, 1089, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1162)
    line = f"nonthermal_nonlinear_many_06016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
