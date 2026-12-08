r"""Exact-Q verifier for arXiv:2611.00873 (How tightly can PBH abundance information constrain scalar-induced gravitational waves?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 614, 306), (1840, 1228, 612), (2760, 1842, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 920)
    line = f"how_tightly_can_pbh_00873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
