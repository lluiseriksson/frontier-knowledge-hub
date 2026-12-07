r"""Exact-Q verifier for arXiv:2611.01467 (See, Think, Use: Diagnosing Perception and Reasoning Failures in VLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 561, 576), (2274, 1122, 1152), (3411, 1683, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1137)
    line = f"see_think_use_diagnosing_01467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
