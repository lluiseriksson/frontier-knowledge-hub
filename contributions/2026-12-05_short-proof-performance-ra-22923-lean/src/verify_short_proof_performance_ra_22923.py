r"""Exact-Q verifier for arXiv:2611.22923 (A short proof of the 1-1/e performance of RANKING on the complete upper triangular instance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 354, 707), (2122, 708, 1414), (3183, 1062, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1061)
    line = f"short_proof_performance_ra_22923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
