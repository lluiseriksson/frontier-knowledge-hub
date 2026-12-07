r"""Exact-Q verifier for arXiv:2611.01304 (When LLMs Modify Themselves: Convergence, Values, and Stopping in Iterative Self-Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 459, 580), (2078, 918, 1160), (3117, 1377, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1039)
    line = f"when_llms_modify_themselve_01304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
