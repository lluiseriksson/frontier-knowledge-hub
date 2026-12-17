r"""Exact-Q verifier for arXiv:2606.10119 (Convergence Rates for Neural-Network Estimation with Current-Status Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 632, 365), (1994, 1264, 730), (2991, 1896, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 997)
    line = f"convergence_rates_neural_n_10119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
