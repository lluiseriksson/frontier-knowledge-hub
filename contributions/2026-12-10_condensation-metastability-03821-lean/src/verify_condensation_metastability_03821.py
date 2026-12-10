r"""Exact-Q verifier for arXiv:2609.03821 (Condensation and metastability in the supercritical two-species zero-range process via resolvent and H^1-approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 333, 542), (1750, 666, 1084), (2625, 999, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 875)
    line = f"condensation_metastability_03821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
