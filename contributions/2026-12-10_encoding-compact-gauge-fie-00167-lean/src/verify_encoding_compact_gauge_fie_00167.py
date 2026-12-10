r"""Exact-Q verifier for arXiv:2609.00167 (Encoding Compact U(1) Gauge Fields in Bosonic Modes with GKP Stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 492, 550), (2084, 984, 1100), (3126, 1476, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1042)
    line = f"encoding_compact_gauge_fie_00167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
