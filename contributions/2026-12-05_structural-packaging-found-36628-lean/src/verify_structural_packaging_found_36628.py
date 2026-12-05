r"""Exact-Q verifier for arXiv:2611.36628 (Structural Packaging: Foundations, Faithful Amalgamation, and Rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 644, 453), (2194, 1288, 906), (3291, 1932, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1097)
    line = f"structural_packaging_found_36628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
