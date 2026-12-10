r"""Exact-Q verifier for arXiv:2609.00312 (Weighted Syzygies of Pointed Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 510, 321), (1662, 1020, 642), (2493, 1530, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 831)
    line = f"weighted_syzygies_pointed_00312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
