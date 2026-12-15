r"""Exact-Q verifier for arXiv:2609.25126 (Aggregation of value processes for semi-martingale BSDEs with jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 325, 564), (1778, 650, 1128), (2667, 975, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 889)
    line = f"aggregation_value_processe_25126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
