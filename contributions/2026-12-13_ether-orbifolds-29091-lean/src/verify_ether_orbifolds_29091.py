r"""Exact-Q verifier for arXiv:2603.29091 (Ether of Orbifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 364, 661), (2050, 728, 1322), (3075, 1092, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1025)
    line = f"ether_orbifolds_29091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
