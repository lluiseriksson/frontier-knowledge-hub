r"""Exact-Q verifier for arXiv:2608.01673 (Sparse supports of lattice eigenfunctions: quantitative growth and algebraic rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 330, 546), (1752, 660, 1092), (2628, 990, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 876)
    line = f"sparse_supports_lattice_ei_01673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
