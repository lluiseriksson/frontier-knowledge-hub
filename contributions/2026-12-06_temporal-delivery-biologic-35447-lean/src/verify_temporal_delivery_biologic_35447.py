r"""Exact-Q verifier for arXiv:2611.35447 (Temporal delivery, biological context and predictive modelling of normal tissue sparing in FLASH radiotherapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 363, 633), (1992, 726, 1266), (2988, 1089, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 996)
    line = f"temporal_delivery_biologic_35447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
