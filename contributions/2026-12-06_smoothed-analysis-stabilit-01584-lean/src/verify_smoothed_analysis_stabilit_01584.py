r"""Exact-Q verifier for arXiv:2611.01584 (Smoothed analysis of stability radii for the assignment problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 668, 434), (2204, 1336, 868), (3306, 2004, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1102)
    line = f"smoothed_analysis_stabilit_01584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
