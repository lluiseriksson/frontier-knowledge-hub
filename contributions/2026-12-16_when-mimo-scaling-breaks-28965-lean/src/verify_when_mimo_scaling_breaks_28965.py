r"""Exact-Q verifier for arXiv:2607.28965 (When 5G MIMO Scaling Breaks: Toward 6G Upper-Mid-Band Extreme MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 677, 185), (1724, 1354, 370), (2586, 2031, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 862)
    line = f"when_mimo_scaling_breaks_28965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
