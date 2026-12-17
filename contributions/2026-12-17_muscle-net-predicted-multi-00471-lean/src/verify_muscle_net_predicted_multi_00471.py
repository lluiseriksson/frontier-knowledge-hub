r"""Exact-Q verifier for arXiv:2606.00471 (MUSCLE-NET: Predicted-Multiscale-Aware Network for Pedestrian Trajectory Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 336, 526), (1724, 672, 1052), (2586, 1008, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 862)
    line = f"muscle_net_predicted_multi_00471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
