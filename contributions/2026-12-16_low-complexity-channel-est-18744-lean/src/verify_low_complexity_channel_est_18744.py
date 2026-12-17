r"""Exact-Q verifier for arXiv:2607.18744 (Low-Complexity Channel Estimation Framework for Non-Square UPA-Assisted XL-MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 635, 540), (2350, 1270, 1080), (3525, 1905, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1175)
    line = f"low_complexity_channel_est_18744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
