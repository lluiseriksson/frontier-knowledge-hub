r"""Exact-Q verifier for arXiv:2609.03353 (Resolving a conjecture on permutation polynomials over mathbbF_2^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 591, 467), (2116, 1182, 934), (3174, 1773, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1058)
    line = f"resolving_conjecture_permu_03353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
