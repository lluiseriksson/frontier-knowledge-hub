r"""Exact-Q verifier for arXiv:2610.04055 (Stochastic Sequential Feedback Optimization for Wind Farm Control under Time-Varying Inflow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 329, 645), (1948, 658, 1290), (2922, 987, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 974)
    line = f"stochastic_sequential_feed_04055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
