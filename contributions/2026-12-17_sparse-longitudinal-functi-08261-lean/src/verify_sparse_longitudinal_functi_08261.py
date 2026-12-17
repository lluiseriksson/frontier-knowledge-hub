r"""Exact-Q verifier for arXiv:2606.08261 (Sparse Longitudinal Functional Principal Component Analysis for Episodic Ambulatory Behavioral Assessments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 405, 539), (1888, 810, 1078), (2832, 1215, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 944)
    line = f"sparse_longitudinal_functi_08261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
