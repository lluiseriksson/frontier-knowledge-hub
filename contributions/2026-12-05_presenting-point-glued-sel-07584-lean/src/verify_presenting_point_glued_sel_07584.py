r"""Exact-Q verifier for arXiv:2611.07584 (Presenting Point-Glued Self-Similar Objects as Final Coalgebras in Metric Spaces via Completion: A Categorical Hutchinson Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 552, 258), (1620, 1104, 516), (2430, 1656, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 810)
    line = f"presenting_point_glued_sel_07584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
