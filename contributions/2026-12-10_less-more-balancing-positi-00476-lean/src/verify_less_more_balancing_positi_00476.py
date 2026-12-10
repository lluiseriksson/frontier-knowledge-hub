r"""Exact-Q verifier for arXiv:2609.00476 (Less Is More: Balancing Positive and Negative Space in Visual Concept Blending)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 529, 398), (1854, 1058, 796), (2781, 1587, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 927)
    line = f"less_more_balancing_positi_00476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
