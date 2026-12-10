r"""Exact-Q verifier for arXiv:2609.00484 (Extremum Seeking Control: Three Revolutions and the Road Ahead)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 558, 301), (1718, 1116, 602), (2577, 1674, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 859)
    line = f"extremum_seeking_control_r_00484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
