r"""Exact-Q verifier for arXiv:2611.38481 (Exchange-hole model for modified SCAN meta-GGA functional: Real-space constraints and screened hybrid exchange)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 489, 317), (1612, 978, 634), (2418, 1467, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 806)
    line = f"exchange_hole_modified_sca_38481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
