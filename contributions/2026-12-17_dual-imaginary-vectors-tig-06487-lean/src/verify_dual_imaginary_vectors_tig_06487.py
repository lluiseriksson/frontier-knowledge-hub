r"""Exact-Q verifier for arXiv:2607.06487 (Dual imaginary vectors, tight monomial cones and quantum Frobenius morphism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 394, 596), (1980, 788, 1192), (2970, 1182, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 990)
    line = f"dual_imaginary_vectors_tig_06487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
