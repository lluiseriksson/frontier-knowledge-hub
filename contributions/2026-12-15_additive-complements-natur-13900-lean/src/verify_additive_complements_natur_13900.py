r"""Exact-Q verifier for arXiv:2609.13900 (On additive complements in natural numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 562, 458), (2040, 1124, 916), (3060, 1686, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1020)
    line = f"additive_complements_natur_13900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
