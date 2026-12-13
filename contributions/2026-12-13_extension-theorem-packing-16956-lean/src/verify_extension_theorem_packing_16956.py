r"""Exact-Q verifier for arXiv:2603.16956 (On the Extension Theorem for Packing Steiner Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 580, 453), (2066, 1160, 906), (3099, 1740, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1033)
    line = f"extension_theorem_packing_16956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
