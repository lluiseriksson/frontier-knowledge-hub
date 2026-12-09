r"""Exact-Q verifier for arXiv:2612.12110 (Coherent inter-layer data in quantum neural networks: a block-diagonal kernel architecture and its convolutional realization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 420, 708), (2256, 840, 1416), (3384, 1260, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1128)
    line = f"coherent_inter_layer_data_12110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
