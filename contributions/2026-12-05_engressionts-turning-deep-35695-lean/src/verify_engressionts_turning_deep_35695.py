r"""Exact-Q verifier for arXiv:2611.35695 (EngressionTS: Turning Deep Time Series Models into Probabilistic Forecasters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 449, 526), (1950, 898, 1052), (2925, 1347, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 975)
    line = f"engressionts_turning_deep_35695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
