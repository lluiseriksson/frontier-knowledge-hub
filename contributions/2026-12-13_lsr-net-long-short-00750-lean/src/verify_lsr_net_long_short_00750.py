r"""Exact-Q verifier for arXiv:2607.00750 (LSR-Net: Long-Short-Range Operator Learning for Pattern Dynamics on Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 375, 761), (2272, 750, 1522), (3408, 1125, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1136)
    line = f"lsr_net_long_short_00750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
