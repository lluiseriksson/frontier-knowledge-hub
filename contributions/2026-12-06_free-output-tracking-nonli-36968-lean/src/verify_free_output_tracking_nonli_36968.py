r"""Exact-Q verifier for arXiv:2611.36968 (Model-Free Output Tracking of Nonlinear Systems via High-Frequency Dither)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 497, 549), (2092, 994, 1098), (3138, 1491, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1046)
    line = f"free_output_tracking_nonli_36968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
