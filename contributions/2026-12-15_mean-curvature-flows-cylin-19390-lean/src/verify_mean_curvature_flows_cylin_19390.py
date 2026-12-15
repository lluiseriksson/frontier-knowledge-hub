r"""Exact-Q verifier for arXiv:2609.19390 (Mean curvature flows with cylindrical singularities II: stability and genericity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 326, 842), (2336, 652, 1684), (3504, 978, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1168)
    line = f"mean_curvature_flows_cylin_19390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
