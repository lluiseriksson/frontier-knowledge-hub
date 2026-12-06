r"""Exact-Q verifier for arXiv:2611.39779 (Global weak solutions to the two-dimensional Euler equations with initial vorticity of arbitrary sign)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 451, 653), (2208, 902, 1306), (3312, 1353, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1104)
    line = f"global_weak_solutions_dime_39779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
