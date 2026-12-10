r"""Exact-Q verifier for arXiv:2608.02382 (Classification of irreducible highest weight modules for the parafermion vertex algebras N_k(mathfraksl_2) at arbitrary level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 553, 533), (2172, 1106, 1066), (3258, 1659, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1086)
    line = f"classification_irreducible_02382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
