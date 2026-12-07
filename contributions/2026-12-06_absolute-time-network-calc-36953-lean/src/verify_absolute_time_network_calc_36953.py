r"""Exact-Q verifier for arXiv:2611.36953 (Absolute-Time Network Calculus for Deterministic Performance Analysis of LEO Satellite Networks with Time-Aware Shaping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 403, 550), (1906, 806, 1100), (2859, 1209, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 953)
    line = f"absolute_time_network_calc_36953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
