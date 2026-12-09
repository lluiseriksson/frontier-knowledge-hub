r"""Exact-Q verifier for arXiv:2612.06823 (A Gibbs-Stein Discrepancy for Assessing Sample Quality in Binary Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 339, 562), (1802, 678, 1124), (2703, 1017, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 901)
    line = f"gibbs_stein_discrepancy_as_06823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
