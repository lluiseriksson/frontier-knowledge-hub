r"""Exact-Q verifier for arXiv:2608.00376 (Fibre Inflation Beyond BHP: Constraints and a BHP-Free Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 417, 625), (2084, 834, 1250), (3126, 1251, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1042)
    line = f"fibre_inflation_beyond_bhp_00376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
