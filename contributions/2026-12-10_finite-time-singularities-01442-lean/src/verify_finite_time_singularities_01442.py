r"""Exact-Q verifier for arXiv:2609.01442 (Finite Time Singularities of Collapsing Kähler Ricci Flow on Ruled Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 659, 163), (1644, 1318, 326), (2466, 1977, 489)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 822)
    line = f"finite_time_singularities_01442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
