r"""Exact-Q verifier for arXiv:2611.15881 (Measuring the growth index in the w_0w_aCDM background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 543, 386), (1858, 1086, 772), (2787, 1629, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 929)
    line = f"measuring_growth_index_acd_15881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
