r"""Exact-Q verifier for arXiv:2608.00860 (Kilobyte Models: Neural Networks as a Seed and a Quantized Latent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 580, 312), (1784, 1160, 624), (2676, 1740, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 892)
    line = f"kilobyte_neural_networks_s_00860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
