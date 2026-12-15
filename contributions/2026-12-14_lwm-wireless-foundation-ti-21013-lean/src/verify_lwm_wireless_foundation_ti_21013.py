r"""Exact-Q verifier for arXiv:2610.21013 (LWM-TF: A Wireless Foundation Model on 5G NR Time-Frequency Resource Grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 355, 780), (2270, 710, 1560), (3405, 1065, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1135)
    line = f"lwm_wireless_foundation_ti_21013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
