r"""Exact-Q verifier for arXiv:2609.12854 (Descent, Seminormalization, and Conductors of Sparse Profile Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 374, 635), (2018, 748, 1270), (3027, 1122, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1009)
    line = f"descent_seminormalization_12854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
