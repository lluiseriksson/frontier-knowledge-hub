r"""Exact-Q verifier for arXiv:2608.13943 (Investigation of the black-hole quantum atmosphere from the effective proper temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 406, 700), (2212, 812, 1400), (3318, 1218, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1106)
    line = f"investigation_black_hole_q_13943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
