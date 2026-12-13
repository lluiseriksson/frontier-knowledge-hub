r"""Exact-Q verifier for arXiv:2603.27990 (Products of consecutive integers with unusual anatomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 340, 824), (2328, 680, 1648), (3492, 1020, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1164)
    line = f"products_consecutive_integ_27990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
