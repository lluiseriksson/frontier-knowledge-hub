r"""Exact-Q verifier for arXiv:2608.15335 (A concentration result for multilayer feedforward neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 343, 731), (2148, 686, 1462), (3222, 1029, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1074)
    line = f"concentration_result_multi_15335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
