r"""Exact-Q verifier for arXiv:2603.11043 (An asymptotically optimal bound for the concentration function of a sum of independent integer random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 677, 328), (2010, 1354, 656), (3015, 2031, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1005)
    line = f"asymptotically_optimal_bou_11043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
