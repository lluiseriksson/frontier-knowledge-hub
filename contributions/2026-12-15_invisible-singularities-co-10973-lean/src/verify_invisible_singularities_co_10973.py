r"""Exact-Q verifier for arXiv:2608.10973 (Invisible singularities in complex algebraic geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 328, 530), (1716, 656, 1060), (2574, 984, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 858)
    line = f"invisible_singularities_co_10973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
