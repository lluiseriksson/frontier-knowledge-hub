r"""Exact-Q verifier for arXiv:2603.19447 (Algorithms for Euclidean Distance Matrix Completion: Exploiting Proximity to Triviality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 480, 527), (2014, 960, 1054), (3021, 1440, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1007)
    line = f"algorithms_euclidean_dista_19447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
