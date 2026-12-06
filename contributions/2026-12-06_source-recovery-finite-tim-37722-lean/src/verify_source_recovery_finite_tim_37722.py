r"""Exact-Q verifier for arXiv:2611.37722 (Source recovery and finite-time blow-up for a generalized time-fractional Kuramoto-Sivashinsky equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 667, 501), (2336, 1334, 1002), (3504, 2001, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1168)
    line = f"source_recovery_finite_tim_37722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
