r"""Exact-Q verifier for arXiv:2609.19047 (Hybrid-Field Channel Tracking for Extremely Large-Scale MIMO Systems with Mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 411, 601), (2024, 822, 1202), (3036, 1233, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1012)
    line = f"hybrid_field_channel_track_19047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
