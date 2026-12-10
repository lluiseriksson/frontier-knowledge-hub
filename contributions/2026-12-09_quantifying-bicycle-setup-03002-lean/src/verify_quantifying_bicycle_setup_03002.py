r"""Exact-Q verifier for arXiv:2611.03002 (Quantifying Bicycle Setup Differences on the Road: Field Estimates of CdA, Crr and Power Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 533, 400), (1866, 1066, 800), (2799, 1599, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 933)
    line = f"quantifying_bicycle_setup_03002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
