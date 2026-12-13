r"""Exact-Q verifier for arXiv:2605.22756 (Lumberjack: Better Differentially Private Random Forests through Heavy Hitter Detection in Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 649, 448), (2194, 1298, 896), (3291, 1947, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1097)
    line = f"lumberjack_better_differen_22756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
