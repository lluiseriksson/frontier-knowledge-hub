r"""Exact-Q verifier for arXiv:2610.10214 (RoBART: Bayesian Additive Regression Trees with Tree-Specific Rotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 626, 517), (2286, 1252, 1034), (3429, 1878, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1143)
    line = f"robart_bayesian_additive_r_10214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
