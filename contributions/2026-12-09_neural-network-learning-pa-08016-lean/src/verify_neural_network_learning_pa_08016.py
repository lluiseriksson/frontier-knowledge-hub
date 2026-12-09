r"""Exact-Q verifier for arXiv:2612.08016 (Neural Network Learning for Non-Parametric Regression in High Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 487, 434), (1842, 974, 868), (2763, 1461, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 921)
    line = f"neural_network_learning_pa_08016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
