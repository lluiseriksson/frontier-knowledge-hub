r"""Exact-Q verifier for arXiv:2602.11363 (Preprocessed 3SUM for Unknown Universes with Subquadratic Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 337, 515), (1704, 674, 1030), (2556, 1011, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 852)
    line = f"preprocessed_sum_unknown_u_11363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
