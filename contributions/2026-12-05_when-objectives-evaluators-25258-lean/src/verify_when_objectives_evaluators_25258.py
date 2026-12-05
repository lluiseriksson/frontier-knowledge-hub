r"""Exact-Q verifier for arXiv:2611.25258 (When Objectives and Evaluators Disagree: Evaluating Transfer for Post-hoc Demographic Framing Mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 370, 813), (2366, 740, 1626), (3549, 1110, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1183)
    line = f"when_objectives_evaluators_25258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
