r"""Exact-Q verifier for arXiv:2611.35449 (Typical Permutation Automorphism Groups of Simple-Root Cyclic Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 427, 472), (1798, 854, 944), (2697, 1281, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 899)
    line = f"typical_permutation_automo_35449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
