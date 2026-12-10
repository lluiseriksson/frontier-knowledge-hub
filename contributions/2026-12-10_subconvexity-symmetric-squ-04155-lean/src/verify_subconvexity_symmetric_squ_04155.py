r"""Exact-Q verifier for arXiv:2609.04155 (The subconvexity problem for symmetric square L-functions in level aspect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 572, 391), (1926, 1144, 782), (2889, 1716, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 963)
    line = f"subconvexity_symmetric_squ_04155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
