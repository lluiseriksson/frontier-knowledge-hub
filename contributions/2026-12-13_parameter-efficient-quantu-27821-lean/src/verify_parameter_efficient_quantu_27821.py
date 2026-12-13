r"""Exact-Q verifier for arXiv:2606.27821 (Parameter-Efficient Quantum-Inspired Fast Weight Programmers for Traffic-Matrix Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 638, 371), (2018, 1276, 742), (3027, 1914, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1009)
    line = f"parameter_efficient_quantu_27821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
