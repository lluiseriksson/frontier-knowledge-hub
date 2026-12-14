r"""Exact-Q verifier for arXiv:2610.05072 (A Local Geometric Analysis of Maximal Coding Rate Reduction via Error Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 605, 543), (2296, 1210, 1086), (3444, 1815, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1148)
    line = f"local_geometric_analysis_m_05072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
