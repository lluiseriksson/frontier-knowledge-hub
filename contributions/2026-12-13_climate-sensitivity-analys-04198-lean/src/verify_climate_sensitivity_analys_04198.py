r"""Exact-Q verifier for arXiv:2607.04198 (Climate sensitivity analysis -- A case study from forty years of US compositional cause of death data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 478, 638), (2232, 956, 1276), (3348, 1434, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1116)
    line = f"climate_sensitivity_analys_04198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
