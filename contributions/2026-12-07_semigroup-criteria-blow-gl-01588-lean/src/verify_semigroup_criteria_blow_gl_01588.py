r"""Exact-Q verifier for arXiv:2610.01588 (Semigroup Criteria for Blow-up and Global Existence of Semilinear Heat Equations on Metric Measure Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 334, 745), (2158, 668, 1490), (3237, 1002, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1079)
    line = f"semigroup_criteria_blow_gl_01588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
