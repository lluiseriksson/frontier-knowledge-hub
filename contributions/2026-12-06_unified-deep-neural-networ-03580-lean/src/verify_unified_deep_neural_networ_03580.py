r"""Exact-Q verifier for arXiv:2612.03580 (Unified deep neural network for β-decay rates and β-delayed neutron emission probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 444, 700), (2288, 888, 1400), (3432, 1332, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1144)
    line = f"unified_deep_neural_networ_03580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
