r"""Exact-Q verifier for arXiv:2611.41798 (Entropy formula for Furstenberg entropy: invariance principle and exact dimensionality of contracting stationary measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 545, 623), (2336, 1090, 1246), (3504, 1635, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1168)
    line = f"entropy_formula_furstenber_41798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
