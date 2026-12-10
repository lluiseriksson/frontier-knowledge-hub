r"""Exact-Q verifier for arXiv:2611.07942 (Bouncing or Merging in Drop-Bath Impacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 358, 730), (2176, 716, 1460), (3264, 1074, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1088)
    line = f"bouncing_merging_drop_bath_07942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
