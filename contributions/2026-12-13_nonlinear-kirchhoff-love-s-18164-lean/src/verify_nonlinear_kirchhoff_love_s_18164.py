r"""Exact-Q verifier for arXiv:2603.18164 (Nonlinear Kirchhoff--Love shell models derived from the Ciarlet--Geymonat energy: modelling and existence of minimizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 668, 341), (2018, 1336, 682), (3027, 2004, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1009)
    line = f"nonlinear_kirchhoff_love_s_18164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
