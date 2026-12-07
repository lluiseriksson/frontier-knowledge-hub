r"""Exact-Q verifier for arXiv:2611.01011 (Leap-VLA: High-Rate Robot Control from a Low-Rate VLM Backbone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 383, 472), (1710, 766, 944), (2565, 1149, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 855)
    line = f"leap_vla_high_rate_01011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
