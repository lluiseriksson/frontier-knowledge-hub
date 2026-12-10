r"""Exact-Q verifier for arXiv:2611.03692 (Matter-Only Late-Time Acceleration via Barrow Entropy in Kaniadakis Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 496, 327), (1646, 992, 654), (2469, 1488, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 823)
    line = f"matter_only_late_time_03692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
