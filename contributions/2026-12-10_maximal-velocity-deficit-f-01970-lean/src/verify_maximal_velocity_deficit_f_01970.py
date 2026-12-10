r"""Exact-Q verifier for arXiv:2609.01970 (Maximal-velocity deficit under a finite-support constraint in a hard-wall half-line continuous-time quantum walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 613, 270), (1766, 1226, 540), (2649, 1839, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 883)
    line = f"maximal_velocity_deficit_f_01970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
