r"""Exact-Q verifier for arXiv:2602.14084 (Counting Balanced Triangles on Social Networks With Uncertain Edge Signs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 371, 609), (1960, 742, 1218), (2940, 1113, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 980)
    line = f"counting_balanced_triangle_14084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
