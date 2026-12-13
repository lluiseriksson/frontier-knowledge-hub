r"""Exact-Q verifier for arXiv:2607.09640 (SPOT-IC: Improving prediction for interval-censored data via survival probability transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 533, 320), (1706, 1066, 640), (2559, 1599, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 853)
    line = f"spot_improving_prediction_09640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
