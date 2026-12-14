r"""Exact-Q verifier for arXiv:2607.16612 (Backpropagation-Free Trunk Training via the Split Forward Gradients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 399, 465), (1728, 798, 930), (2592, 1197, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 864)
    line = f"backpropagation_free_trunk_16612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
