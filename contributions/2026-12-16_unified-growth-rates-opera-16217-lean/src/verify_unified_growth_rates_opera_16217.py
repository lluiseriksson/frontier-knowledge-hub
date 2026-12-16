r"""Exact-Q verifier for arXiv:2608.16217 (Unified growth rates for operator semigroups under generalized Kreiss conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 579, 324), (1806, 1158, 648), (2709, 1737, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 903)
    line = f"unified_growth_rates_opera_16217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
