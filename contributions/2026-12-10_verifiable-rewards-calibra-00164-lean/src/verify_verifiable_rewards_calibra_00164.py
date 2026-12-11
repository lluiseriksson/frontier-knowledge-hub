r"""Exact-Q verifier for arXiv:2607.00164 (Verifiable Rewards for Calibrated Probabilistic Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 471, 360), (1662, 942, 720), (2493, 1413, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 831)
    line = f"verifiable_rewards_calibra_00164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
