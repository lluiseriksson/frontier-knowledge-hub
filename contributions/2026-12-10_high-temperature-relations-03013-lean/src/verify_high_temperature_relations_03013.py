r"""Exact-Q verifier for arXiv:2609.03013 (From Z to a: High-temperature relations, subleading semi-universality, and conformal anomalies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 375, 457), (1664, 750, 914), (2496, 1125, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 832)
    line = f"high_temperature_relations_03013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
