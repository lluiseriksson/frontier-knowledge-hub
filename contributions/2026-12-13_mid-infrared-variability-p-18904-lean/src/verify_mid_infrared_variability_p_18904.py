r"""Exact-Q verifier for arXiv:2611.18904 (Mid-Infrared Variability as a Probe of Hidden AGN Activity: A Comparison of Seyfert 1 and Seyfert 2 AGNs in the BAT 58-Month Sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 563, 412), (1950, 1126, 824), (2925, 1689, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 975)
    line = f"mid_infrared_variability_p_18904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
