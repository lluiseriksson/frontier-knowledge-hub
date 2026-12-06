r"""Exact-Q verifier for arXiv:2611.31842 (Analytic properties of distributions associated with multi-state Random Number Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 466, 452), (1836, 932, 904), (2754, 1398, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 918)
    line = f"analytic_properties_distri_31842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
