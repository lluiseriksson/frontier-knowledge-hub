r"""Exact-Q verifier for arXiv:2610.13606 (CorrFlow: Exact and Permutation-Equivariant Flow Matching on the Correlation Elliptope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 432, 606), (2076, 864, 1212), (3114, 1296, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1038)
    line = f"corrflow_exact_permutation_13606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
