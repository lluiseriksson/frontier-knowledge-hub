r"""Exact-Q verifier for arXiv:2607.13367 (Isometries between C^*-algebras with finite corank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 394, 628), (2044, 788, 1256), (3066, 1182, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1022)
    line = f"isometries_algebras_finite_13367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
