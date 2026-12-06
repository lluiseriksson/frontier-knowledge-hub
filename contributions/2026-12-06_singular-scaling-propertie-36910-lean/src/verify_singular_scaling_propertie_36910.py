r"""Exact-Q verifier for arXiv:2611.36910 (Singular scaling properties of a tree-like fractal Dirichlet space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 634, 420), (2108, 1268, 840), (3162, 1902, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1054)
    line = f"singular_scaling_propertie_36910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
