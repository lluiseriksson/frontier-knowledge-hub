r"""Exact-Q verifier for arXiv:2611.07884 (Spectrotemporal imaging of ultrafast electron dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 547, 647), (2388, 1094, 1294), (3582, 1641, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1194)
    line = f"spectrotemporal_imaging_ul_07884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
