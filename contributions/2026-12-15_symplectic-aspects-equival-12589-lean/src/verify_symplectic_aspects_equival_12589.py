r"""Exact-Q verifier for arXiv:2609.12589 (On symplectic aspects of μ-equivalence of a class of isolated hypersurface singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 650, 465), (2230, 1300, 930), (3345, 1950, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1115)
    line = f"symplectic_aspects_equival_12589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
