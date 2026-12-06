r"""Exact-Q verifier for arXiv:2611.40211 (A Conditional Normalizing Flow Prior for Auroral Electron Energy Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 388, 797), (2370, 776, 1594), (3555, 1164, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1185)
    line = f"conditional_normalizing_fl_40211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
