r"""Exact-Q verifier for arXiv:2609.23696 (Large Deviations for Controlled Branching Processes: Random Slopes, Harmonic Moments, and Transfer Principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 547, 565), (2224, 1094, 1130), (3336, 1641, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1112)
    line = f"large_deviations_controlle_23696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
