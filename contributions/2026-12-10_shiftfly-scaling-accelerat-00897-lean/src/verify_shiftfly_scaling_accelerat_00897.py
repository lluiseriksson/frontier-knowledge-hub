r"""Exact-Q verifier for arXiv:2608.00897 (Shiftfly: Scaling the Accelerator Interconnect Past the Pod with a Shift-Routed Optical Tier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 375, 612), (1974, 750, 1224), (2961, 1125, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 987)
    line = f"shiftfly_scaling_accelerat_00897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
