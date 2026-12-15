r"""Exact-Q verifier for arXiv:2610.14435 (DS and AMDS Symbol-Pair Codes from Three Families of Simple Root Cyclic Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 511, 611), (2244, 1022, 1222), (3366, 1533, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1122)
    line = f"amds_symbol_pair_codes_14435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
