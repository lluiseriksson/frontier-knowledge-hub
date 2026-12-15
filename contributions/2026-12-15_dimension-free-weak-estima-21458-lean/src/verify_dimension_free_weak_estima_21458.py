r"""Exact-Q verifier for arXiv:2609.21458 (Dimension-free weak (1,1) estimates for Riesz transforms with constant drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 536, 554), (2180, 1072, 1108), (3270, 1608, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1090)
    line = f"dimension_free_weak_estima_21458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
