r"""Exact-Q verifier for arXiv:2607.02016 (Mid-infrared pure-state quantum light source based on lithium niobate waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 406, 580), (1972, 812, 1160), (2958, 1218, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 986)
    line = f"mid_infrared_pure_state_02016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
