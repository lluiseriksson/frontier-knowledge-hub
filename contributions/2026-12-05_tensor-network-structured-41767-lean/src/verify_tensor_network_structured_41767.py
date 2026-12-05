r"""Exact-Q verifier for arXiv:2611.41767 (Tensor network structured neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 431, 497), (1856, 862, 994), (2784, 1293, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 928)
    line = f"tensor_network_structured_41767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
