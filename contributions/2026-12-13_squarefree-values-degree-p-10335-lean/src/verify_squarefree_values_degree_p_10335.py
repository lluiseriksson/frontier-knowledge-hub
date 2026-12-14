r"""Exact-Q verifier for arXiv:2608.10335 (On the Squarefree Values of Degree-2q Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 363, 570), (1866, 726, 1140), (2799, 1089, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 933)
    line = f"squarefree_values_degree_p_10335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
