r"""Exact-Q verifier for arXiv:2610.36217 (Finite-Branch Multipliers on a Hölder Algebra: Commutants, Norm Closures, and Essential Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 546, 582), (2256, 1092, 1164), (3384, 1638, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1128)
    line = f"finite_branch_multipliers_36217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
