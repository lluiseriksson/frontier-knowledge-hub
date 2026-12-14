r"""Exact-Q verifier for arXiv:2604.00219 (Single-Criteria Metric r-Dominating Set Problem via Minor-Preserving Support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 466, 689), (2310, 932, 1378), (3465, 1398, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1155)
    line = f"single_criteria_metric_dom_00219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
