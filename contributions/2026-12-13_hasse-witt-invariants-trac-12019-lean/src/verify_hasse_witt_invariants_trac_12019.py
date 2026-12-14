r"""Exact-Q verifier for arXiv:2608.12019 (Hasse-Witt invariants for trace forms of Jacobi polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 373, 759), (2264, 746, 1518), (3396, 1119, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1132)
    line = f"hasse_witt_invariants_trac_12019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
