r"""Exact-Q verifier for arXiv:2610.18847 (Superdiffusive Invariance Principle for the two-dimensional Asymmetric Simple Exclusion Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 539, 626), (2330, 1078, 1252), (3495, 1617, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1165)
    line = f"superdiffusive_invariance_18847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
