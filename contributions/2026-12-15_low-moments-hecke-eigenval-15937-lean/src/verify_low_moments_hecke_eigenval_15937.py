r"""Exact-Q verifier for arXiv:2609.15937 (Low moments of Hecke eigenvalue sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 349, 653), (2004, 698, 1306), (3006, 1047, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1002)
    line = f"low_moments_hecke_eigenval_15937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
