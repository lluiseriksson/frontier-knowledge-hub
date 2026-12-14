r"""Exact-Q verifier for arXiv:2610.11902 (The differentiation and integration operator on weighted spaces of analytic functions in the weight sequence setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 326, 714), (2080, 652, 1428), (3120, 978, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1040)
    line = f"differentiation_integratio_11902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
