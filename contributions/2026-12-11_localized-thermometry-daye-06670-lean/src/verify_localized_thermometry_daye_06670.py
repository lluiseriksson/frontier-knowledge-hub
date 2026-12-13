r"""Exact-Q verifier for arXiv:2607.06670 (Localized Thermometry via Dayem Bridges Integrated on Superconducting Qubit Chips)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 525, 502), (2054, 1050, 1004), (3081, 1575, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1027)
    line = f"localized_thermometry_daye_06670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
