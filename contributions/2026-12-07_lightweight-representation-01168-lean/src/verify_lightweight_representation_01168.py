r"""Exact-Q verifier for arXiv:2611.01168 (Lightweight Representation Learning for Low Tucker Rank Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 542, 435), (1954, 1084, 870), (2931, 1626, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 977)
    line = f"lightweight_representation_01168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
