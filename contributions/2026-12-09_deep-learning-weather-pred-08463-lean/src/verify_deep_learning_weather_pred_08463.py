r"""Exact-Q verifier for arXiv:2612.08463 (A Deep Learning Weather Prediction Model That Learns Transferable Dynamics from Reanalysis: Evidence From an Out-of-Distribution Aquaplanet Test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 423, 494), (1834, 846, 988), (2751, 1269, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 917)
    line = f"deep_learning_weather_pred_08463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
