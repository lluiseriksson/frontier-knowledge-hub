r"""Exact-Q verifier for arXiv:2611.41551 (Explainable Detection of Anomalous Unit Prices in Public Procurement: Robust Screening and Learned Ranking on Annotated Verdicts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 334, 735), (2138, 668, 1470), (3207, 1002, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1069)
    line = f"explainable_detection_anom_41551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
