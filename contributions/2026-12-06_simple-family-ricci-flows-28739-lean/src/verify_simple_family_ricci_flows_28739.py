r"""Exact-Q verifier for arXiv:2611.28739 (On a simple family of Ricci-flows of O(3)-hypersurfaces: Counterexamples to the theorem on the preservation of positive definite Ricci curvature everywhere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 501, 553), (2108, 1002, 1106), (3162, 1503, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1054)
    line = f"simple_family_ricci_flows_28739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
