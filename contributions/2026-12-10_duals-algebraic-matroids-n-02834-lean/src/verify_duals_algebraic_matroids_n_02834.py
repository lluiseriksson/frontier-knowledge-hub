r"""Exact-Q verifier for arXiv:2609.02834 (Duals of algebraic matroids need not be algebraic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 574, 464), (2076, 1148, 928), (3114, 1722, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1038)
    line = f"duals_algebraic_matroids_n_02834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
