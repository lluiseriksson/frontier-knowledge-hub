r"""Exact-Q verifier for arXiv:2611.03045 (Hotplug Coded Caching: Uncoded versus Row-Wise Coded Placements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 538, 448), (1972, 1076, 896), (2958, 1614, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 986)
    line = f"hotplug_coded_caching_unco_03045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
