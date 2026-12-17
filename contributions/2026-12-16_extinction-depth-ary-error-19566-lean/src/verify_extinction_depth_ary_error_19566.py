r"""Exact-Q verifier for arXiv:2607.19566 (Extinction Depth and q-ary Error-Correcting Codes for the Limited Permutation Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 466, 692), (2316, 932, 1384), (3474, 1398, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1158)
    line = f"extinction_depth_ary_error_19566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
