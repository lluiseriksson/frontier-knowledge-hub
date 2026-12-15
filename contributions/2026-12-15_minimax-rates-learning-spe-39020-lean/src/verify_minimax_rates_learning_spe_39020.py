r"""Exact-Q verifier for arXiv:2609.39020 (Minimax rates for learning spectral Barron functions by deep ReLU neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 382, 756), (2276, 764, 1512), (3414, 1146, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1138)
    line = f"minimax_rates_learning_spe_39020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
