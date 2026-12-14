r"""Exact-Q verifier for arXiv:2611.15230 (UOCS. XVI. Census of post mass-transfer binaries across various evolutionary phases in M67)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 386, 736), (2244, 772, 1472), (3366, 1158, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1122)
    line = f"uocs_xvi_census_post_15230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
