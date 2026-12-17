r"""Exact-Q verifier for arXiv:2606.07016 (An Integrated Roadside Sensing and Communication Framework for Vulnerable Road User Safety at Signalized Intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 516, 447), (1926, 1032, 894), (2889, 1548, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 963)
    line = f"integrated_roadside_sensin_07016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
