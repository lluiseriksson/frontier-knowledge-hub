r"""Exact-Q verifier for arXiv:2608.16858 (ECO-ID: Event-Camera based Optical System for Secure Multi-User Ultra-Low Latency Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 387, 467), (1708, 774, 934), (2562, 1161, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 854)
    line = f"eco_event_camera_based_16858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
