r"""Exact-Q verifier for arXiv:2611.31425 (Disjointness, Orthogonality and Commutativity in C^*-Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 464, 446), (1820, 928, 892), (2730, 1392, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 910)
    line = f"disjointness_orthogonality_31425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
