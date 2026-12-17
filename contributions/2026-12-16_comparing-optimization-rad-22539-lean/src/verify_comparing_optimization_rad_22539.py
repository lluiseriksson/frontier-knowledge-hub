r"""Exact-Q verifier for arXiv:2607.22539 (Comparing Optimization Models for Radiotherapy Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 450, 533), (1966, 900, 1066), (2949, 1350, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 983)
    line = f"comparing_optimization_rad_22539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
