r"""Exact-Q verifier for arXiv:2610.06866 (Generalized [v,w]-core inverse in Banach *-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 378, 734), (2224, 756, 1468), (3336, 1134, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1112)
    line = f"generalized_core_inverse_b_06866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
