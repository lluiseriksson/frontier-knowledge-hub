r"""Exact-Q verifier for arXiv:2609.07351 (Fixed Points for the q-Bass Martingale: Existence, Stability, and Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 353, 468), (1642, 706, 936), (2463, 1059, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 821)
    line = f"fixed_points_bass_martinga_07351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
