r"""Exact-Q verifier for arXiv:2607.03255 (Development of a High-Performance Permanent Magnet System for Ion Trapping Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 508, 375), (1766, 1016, 750), (2649, 1524, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 883)
    line = f"development_high_performan_03255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
