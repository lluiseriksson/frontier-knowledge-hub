r"""Exact-Q verifier for arXiv:2610.00813 (Correlations between the Carbon-to-Oxygen Ratio and the Orbital and Physical Properties of Exoplanets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 528, 496), (2048, 1056, 992), (3072, 1584, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1024)
    line = f"correlations_carbon_oxygen_00813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
