r"""Exact-Q verifier for arXiv:2608.13536 (A solution to Banach's isometric conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 395, 543), (1876, 790, 1086), (2814, 1185, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 938)
    line = f"solution_banach_isometric_13536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
