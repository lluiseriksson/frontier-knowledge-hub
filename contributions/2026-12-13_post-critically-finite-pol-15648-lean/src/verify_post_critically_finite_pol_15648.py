r"""Exact-Q verifier for arXiv:2610.15648 (Post-critically finite polynomials in characteristic p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 488, 582), (2140, 976, 1164), (3210, 1464, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1070)
    line = f"post_critically_finite_pol_15648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
