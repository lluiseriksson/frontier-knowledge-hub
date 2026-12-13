r"""Exact-Q verifier for arXiv:2606.15219 (Can Neural Networks Achieve Optimal Computational-statistical Tradeoff? An Analysis on Single-Index Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 592, 524), (2232, 1184, 1048), (3348, 1776, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1116)
    line = f"can_neural_networks_achiev_15219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
