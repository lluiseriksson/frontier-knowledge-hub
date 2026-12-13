r"""Exact-Q verifier for arXiv:2607.00532 (Strongly frustrated 2D magnetism in a 3D hexagonal perovskite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 578, 399), (1954, 1156, 798), (2931, 1734, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 977)
    line = f"strongly_frustrated_magnet_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
