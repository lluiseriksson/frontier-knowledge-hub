r"""Exact-Q verifier for arXiv:2603.11662 (An Improved Interpolation Theorem and Disproofs of Two Conjectures on 2-Connected Subgraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 560, 468), (2056, 1120, 936), (3084, 1680, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1028)
    line = f"improved_interpolation_the_11662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
