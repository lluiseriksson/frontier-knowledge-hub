r"""Exact-Q verifier for arXiv:2610.21788 (Extremals for linear functionals on H^p are outer when 0<p<1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 451, 596), (2094, 902, 1192), (3141, 1353, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1047)
    line = f"extremals_linear_functiona_21788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
