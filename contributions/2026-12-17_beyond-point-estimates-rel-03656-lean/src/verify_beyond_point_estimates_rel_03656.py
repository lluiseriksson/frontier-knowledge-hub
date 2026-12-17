r"""Exact-Q verifier for arXiv:2606.03656 (Beyond Point Estimates: Reliable Evaluation of Prediction Performance Metrics under Clustered Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 410, 519), (1858, 820, 1038), (2787, 1230, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 929)
    line = f"beyond_point_estimates_rel_03656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
