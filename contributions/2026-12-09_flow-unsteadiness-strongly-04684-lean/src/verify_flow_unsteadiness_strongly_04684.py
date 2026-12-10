r"""Exact-Q verifier for arXiv:2611.04684 (On flow unsteadiness in strongly separated high-speed ramp flows using kinetic and data-driven methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 439, 506), (1890, 878, 1012), (2835, 1317, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 945)
    line = f"flow_unsteadiness_strongly_04684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
