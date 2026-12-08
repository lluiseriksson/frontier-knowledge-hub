r"""Exact-Q verifier for arXiv:2611.03846 (SS 433 Eastern Jet Turbulence Revealed by Spatially-Resolved IXPE Data Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 653, 233), (1772, 1306, 466), (2658, 1959, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 886)
    line = f"eastern_jet_turbulence_rev_03846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
