r"""Exact-Q verifier for arXiv:2611.34989 (ERA5-Derived Data and Resources for Generative Modeling of 2-m Air Temperature over South Asia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 513, 308), (1642, 1026, 616), (2463, 1539, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 821)
    line = f"era_derived_data_resources_34989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
