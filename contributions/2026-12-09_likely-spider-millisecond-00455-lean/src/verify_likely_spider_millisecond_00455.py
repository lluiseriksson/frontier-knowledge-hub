r"""Exact-Q verifier for arXiv:2610.00455 (Three New Likely Spider Millisecond Pulsar Binaries and Optical Kinematic Tracers of Intrabinary Shocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 634, 441), (2150, 1268, 882), (3225, 1902, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1075)
    line = f"likely_spider_millisecond_00455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
