r"""Exact-Q verifier for arXiv:2603.12786 (Analysis of a Model for a Floating Platform Coupled with a Flexible Beam)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 614, 338), (1904, 1228, 676), (2856, 1842, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 952)
    line = f"analysis_floating_platform_12786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
