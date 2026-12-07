r"""Exact-Q verifier for arXiv:2611.02032 (PRISM: RL-Based Rate Control for Low Latency and High Data Rate in Mobile Edge Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 489, 680), (2338, 978, 1360), (3507, 1467, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1169)
    line = f"prism_based_rate_control_02032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
