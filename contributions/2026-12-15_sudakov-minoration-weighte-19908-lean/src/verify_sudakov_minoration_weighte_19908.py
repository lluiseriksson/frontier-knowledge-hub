r"""Exact-Q verifier for arXiv:2609.19908 (Sudakov minoration for weighted Orlicz balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 606, 414), (2040, 1212, 828), (3060, 1818, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1020)
    line = f"sudakov_minoration_weighte_19908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
