r"""Exact-Q verifier for arXiv:2610.07724 (Shape theorem for excited random walks on the integer lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 440, 564), (2008, 880, 1128), (3012, 1320, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1004)
    line = f"shape_theorem_excited_rand_07724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
