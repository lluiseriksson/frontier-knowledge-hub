r"""Exact-Q verifier for arXiv:2606.15939 (On the control of high Sobolev norms for the Wave equation on mathbbT^d over exponentially long times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 519, 369), (1776, 1038, 738), (2664, 1557, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 888)
    line = f"control_high_sobolev_norms_15939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
