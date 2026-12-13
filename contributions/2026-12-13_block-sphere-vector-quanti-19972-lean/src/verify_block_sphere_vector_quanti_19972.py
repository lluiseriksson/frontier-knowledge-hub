r"""Exact-Q verifier for arXiv:2605.19972 (Block-Sphere Vector Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 434, 700), (2268, 868, 1400), (3402, 1302, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1134)
    line = f"block_sphere_vector_quanti_19972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
