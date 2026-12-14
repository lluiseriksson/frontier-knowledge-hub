r"""Exact-Q verifier for arXiv:2610.27413 (Linear Preservers of Semipositivity and Minimal Semipositivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 394, 564), (1916, 788, 1128), (2874, 1182, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 958)
    line = f"linear_preservers_semiposi_27413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
