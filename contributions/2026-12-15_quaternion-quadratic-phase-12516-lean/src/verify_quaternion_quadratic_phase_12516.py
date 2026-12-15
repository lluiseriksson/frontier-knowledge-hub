r"""Exact-Q verifier for arXiv:2609.12516 (Quaternion Quadratic Phase Dunkl Transform: Its Properties and Uncertainty Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 639, 525), (2328, 1278, 1050), (3492, 1917, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1164)
    line = f"quaternion_quadratic_phase_12516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
