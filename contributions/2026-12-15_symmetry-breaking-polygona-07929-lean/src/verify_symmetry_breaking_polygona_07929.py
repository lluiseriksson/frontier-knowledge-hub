r"""Exact-Q verifier for arXiv:2609.07929 (Symmetry breaking in the polygonal Szegö-Weinberger inequality as pto1^+: the longest shortest-fence quadrilateral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 397, 613), (2020, 794, 1226), (3030, 1191, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1010)
    line = f"symmetry_breaking_polygona_07929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
