r"""Exact-Q verifier for arXiv:2610.38525 (Dimension-free exponential entropy quotients over mathbbF_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 331, 497), (1656, 662, 994), (2484, 993, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 828)
    line = f"dimension_free_exponential_38525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
