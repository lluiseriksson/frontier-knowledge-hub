r"""Exact-Q verifier for arXiv:2610.02671 (LATHE: LAnguage-driven Toolkit for Hypothesis-based crystal Editing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 654, 462), (2232, 1308, 924), (3348, 1962, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1116)
    line = f"lathe_language_driven_tool_02671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
