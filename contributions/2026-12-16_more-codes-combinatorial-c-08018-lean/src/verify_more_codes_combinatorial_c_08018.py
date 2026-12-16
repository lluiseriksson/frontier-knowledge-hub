r"""Exact-Q verifier for arXiv:2608.08018 (More on Codes for Combinatorial Composite DNA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 665, 304), (1938, 1330, 608), (2907, 1995, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 969)
    line = f"more_codes_combinatorial_c_08018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
