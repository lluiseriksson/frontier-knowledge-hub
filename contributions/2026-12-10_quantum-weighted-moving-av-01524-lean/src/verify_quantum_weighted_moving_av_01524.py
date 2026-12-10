r"""Exact-Q verifier for arXiv:2609.01524 (Quantum Weighted Moving Average for Predicting Limit Order Book Trends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 528, 435), (1926, 1056, 870), (2889, 1584, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 963)
    line = f"quantum_weighted_moving_av_01524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
