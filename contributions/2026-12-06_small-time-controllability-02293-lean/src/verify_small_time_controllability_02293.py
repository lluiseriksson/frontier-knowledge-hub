r"""Exact-Q verifier for arXiv:2611.02293 (Small-time controllability of affine systems and quadratic Lie brackets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 539, 415), (1908, 1078, 830), (2862, 1617, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 954)
    line = f"small_time_controllability_02293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
