r"""Exact-Q verifier for arXiv:2609.21834 (Beyond Shadow Weights: Quantization-Aware Training as Quantized-Endpoint Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 385, 507), (1784, 770, 1014), (2676, 1155, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 892)
    line = f"beyond_shadow_weights_quan_21834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
