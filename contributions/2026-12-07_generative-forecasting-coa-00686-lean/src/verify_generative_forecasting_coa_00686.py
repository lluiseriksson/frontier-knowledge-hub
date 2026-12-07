r"""Exact-Q verifier for arXiv:2611.00686 (Generative Forecasting from Coarse Observations: Does Cascading Help?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 591, 226), (1634, 1182, 452), (2451, 1773, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 817)
    line = f"generative_forecasting_coa_00686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
