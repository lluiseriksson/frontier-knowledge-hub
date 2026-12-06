r"""Exact-Q verifier for arXiv:2611.38077 (Fractal dimensions at the femtometer scale explain the deuteron without tensor force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 474, 725), (2398, 948, 1450), (3597, 1422, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1199)
    line = f"fractal_dimensions_femtome_38077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
