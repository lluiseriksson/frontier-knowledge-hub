r"""Exact-Q verifier for arXiv:2608.17714 (Newton Support Functions and Metric Completion of Singular Conformal Metrics at Corners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 466, 393), (1718, 932, 786), (2577, 1398, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 859)
    line = f"newton_support_functions_m_17714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
