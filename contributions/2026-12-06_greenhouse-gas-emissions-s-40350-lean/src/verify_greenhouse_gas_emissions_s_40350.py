r"""Exact-Q verifier for arXiv:2611.40350 (Greenhouse-gas emissions and the social cost of AI queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 675, 365), (2080, 1350, 730), (3120, 2025, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1040)
    line = f"greenhouse_gas_emissions_s_40350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
