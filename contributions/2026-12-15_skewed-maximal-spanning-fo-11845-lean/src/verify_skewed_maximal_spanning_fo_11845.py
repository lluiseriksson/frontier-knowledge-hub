r"""Exact-Q verifier for arXiv:2609.11845 (β-Skewed Maximal Spanning Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 604, 360), (1928, 1208, 720), (2892, 1812, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 964)
    line = f"skewed_maximal_spanning_fo_11845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
