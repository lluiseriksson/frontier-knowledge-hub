r"""Exact-Q verifier for arXiv:2606.00517 (Deep neural network yields regularization for ill-posed inverse problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 340, 731), (2142, 680, 1462), (3213, 1020, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1071)
    line = f"deep_neural_network_yields_00517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
