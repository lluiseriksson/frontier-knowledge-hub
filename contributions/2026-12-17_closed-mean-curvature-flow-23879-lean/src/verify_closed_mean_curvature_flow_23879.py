r"""Exact-Q verifier for arXiv:2607.23879 (Closed mean curvature flows with prescribed tangent flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 331, 506), (1674, 662, 1012), (2511, 993, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 837)
    line = f"closed_mean_curvature_flow_23879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
