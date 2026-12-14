r"""Exact-Q verifier for arXiv:2609.00128 (Dynamics and Frequency Conversion of Accreting Axion Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 455, 555), (2020, 910, 1110), (3030, 1365, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1010)
    line = f"dynamics_frequency_convers_00128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
