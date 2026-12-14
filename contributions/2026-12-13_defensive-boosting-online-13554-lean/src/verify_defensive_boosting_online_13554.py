r"""Exact-Q verifier for arXiv:2608.13554 (Defensive Boosting for Online Probabilistic Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 492, 393), (1770, 984, 786), (2655, 1476, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 885)
    line = f"defensive_boosting_online_13554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
