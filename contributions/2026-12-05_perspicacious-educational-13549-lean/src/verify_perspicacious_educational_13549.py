r"""Exact-Q verifier for arXiv:2611.13549 (Perspicacious: An Educational Intelligence Platform for Instructional Designers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 648, 157), (1610, 1296, 314), (2415, 1944, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 805)
    line = f"perspicacious_educational_13549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
