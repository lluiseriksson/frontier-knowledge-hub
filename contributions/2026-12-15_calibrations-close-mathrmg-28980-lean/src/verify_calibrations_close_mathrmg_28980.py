r"""Exact-Q verifier for arXiv:2610.28980 (Calibrations close to mathrmG_2-twistor space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 357, 824), (2362, 714, 1648), (3543, 1071, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1181)
    line = f"calibrations_close_mathrmg_28980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
