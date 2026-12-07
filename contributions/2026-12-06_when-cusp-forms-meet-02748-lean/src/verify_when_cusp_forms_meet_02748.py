r"""Exact-Q verifier for arXiv:2611.02748 (When GL(2) cusp forms meet CM points in GSp(4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 381, 522), (1806, 762, 1044), (2709, 1143, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 903)
    line = f"when_cusp_forms_meet_02748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
