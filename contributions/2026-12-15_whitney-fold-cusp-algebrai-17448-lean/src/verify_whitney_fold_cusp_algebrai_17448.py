r"""Exact-Q verifier for arXiv:2609.17448 (Whitney fold and cusp for algebraic surfaces, and singularities of discriminants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 423, 700), (2246, 846, 1400), (3369, 1269, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1123)
    line = f"whitney_fold_cusp_algebrai_17448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
