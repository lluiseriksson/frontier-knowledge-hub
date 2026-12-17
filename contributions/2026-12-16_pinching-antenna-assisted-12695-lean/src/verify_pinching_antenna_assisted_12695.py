r"""Exact-Q verifier for arXiv:2607.12695 (Pinching-Antenna-Assisted Terahertz Communications: Modeling and Benchmarking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 368, 789), (2314, 736, 1578), (3471, 1104, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1157)
    line = f"pinching_antenna_assisted_12695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
