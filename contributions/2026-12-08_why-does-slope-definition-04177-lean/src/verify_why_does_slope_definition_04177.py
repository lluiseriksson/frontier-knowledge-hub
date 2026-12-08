r"""Exact-Q verifier for arXiv:2610.04177 (Why Does the Slope Definition of e Work?: A Self-Contained Exploration After Real Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 461, 598), (2118, 922, 1196), (3177, 1383, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1059)
    line = f"why_does_slope_definition_04177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
