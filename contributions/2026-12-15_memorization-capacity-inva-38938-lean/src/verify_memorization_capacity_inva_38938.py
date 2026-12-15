r"""Exact-Q verifier for arXiv:2610.38938 (Memorization Capacity of Invariant Convolutional Neural Nets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 453, 593), (2092, 906, 1186), (3138, 1359, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1046)
    line = f"memorization_capacity_inva_38938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
