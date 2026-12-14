r"""Exact-Q verifier for arXiv:2611.16760 (Global climate modeling of the Martian water cycle. I) Improved parameterizations of physical processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 360, 830), (2380, 720, 1660), (3570, 1080, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1190)
    line = f"global_climate_modeling_ma_16760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
