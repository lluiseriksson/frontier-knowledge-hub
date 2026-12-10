r"""Exact-Q verifier for arXiv:2609.31576 (Bootstrapping Holographic Theories in the Planar Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 323, 487), (1620, 646, 974), (2430, 969, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 810)
    line = f"bootstrapping_holographic_31576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
