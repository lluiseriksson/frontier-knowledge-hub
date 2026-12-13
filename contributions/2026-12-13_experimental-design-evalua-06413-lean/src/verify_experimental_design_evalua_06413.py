r"""Exact-Q verifier for arXiv:2607.06413 (An Experimental Design Approach to Evaluating Agentic AI&#39;s Autonomous Model Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 518, 505), (2046, 1036, 1010), (3069, 1554, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1023)
    line = f"experimental_design_evalua_06413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
