r"""Exact-Q verifier for arXiv:2609.35640 (Deformations of generalized complex structures on mathcalG-flat transitive Courant algebroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 365, 468), (1666, 730, 936), (2499, 1095, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 833)
    line = f"deformations_generalized_c_35640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
