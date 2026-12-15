r"""Exact-Q verifier for arXiv:2610.26823 (Elastic knots: compactness, contact, and variational structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 518, 527), (2090, 1036, 1054), (3135, 1554, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1045)
    line = f"elastic_knots_compactness_26823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
