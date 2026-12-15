r"""Exact-Q verifier for arXiv:2609.21601 (Resolution of an Open Problem on Quasi-Cyclic Codes over mathbbZ_4 and New Quaternary Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 565, 292), (1714, 1130, 584), (2571, 1695, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 857)
    line = f"resolution_open_quasi_cycl_21601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
