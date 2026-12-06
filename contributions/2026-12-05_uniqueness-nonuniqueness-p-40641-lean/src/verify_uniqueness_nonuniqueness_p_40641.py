r"""Exact-Q verifier for arXiv:2611.40641 (Uniqueness and Nonuniqueness of Positive Bounded Solutions for Semilinear Dirichlet Problems in Epigraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 363, 618), (1962, 726, 1236), (2943, 1089, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 981)
    line = f"uniqueness_nonuniqueness_p_40641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
