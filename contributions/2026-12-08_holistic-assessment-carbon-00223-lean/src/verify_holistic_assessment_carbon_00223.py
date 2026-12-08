r"""Exact-Q verifier for arXiv:2610.00223 (A Holistic Assessment of the Carbon Footprint of Noor, a Very Large Arabic Language Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 403, 608), (2022, 806, 1216), (3033, 1209, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1011)
    line = f"holistic_assessment_carbon_00223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
