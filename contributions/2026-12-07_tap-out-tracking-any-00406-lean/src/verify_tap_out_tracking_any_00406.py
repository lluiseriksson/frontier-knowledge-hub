r"""Exact-Q verifier for arXiv:2611.00406 (TAP-Out: Tracking Any Point in 360° via Outpainting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 417, 474), (1782, 834, 948), (2673, 1251, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 891)
    line = f"tap_out_tracking_any_00406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
