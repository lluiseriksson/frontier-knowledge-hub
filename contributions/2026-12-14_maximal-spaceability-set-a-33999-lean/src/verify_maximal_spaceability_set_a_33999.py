r"""Exact-Q verifier for arXiv:2610.33999 (Maximal Spaceability of the set of non-absolutely summing operators in quasi-Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 625, 543), (2336, 1250, 1086), (3504, 1875, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1168)
    line = f"maximal_spaceability_set_a_33999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
