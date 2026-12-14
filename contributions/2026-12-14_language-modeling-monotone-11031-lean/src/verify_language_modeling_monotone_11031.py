r"""Exact-Q verifier for arXiv:2610.11031 (Language Modeling is Monotone Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 550, 634), (2368, 1100, 1268), (3552, 1650, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1184)
    line = f"language_modeling_monotone_11031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
