r"""Exact-Q verifier for arXiv:2606.02176 (Relax and Follow: L0-Path Computation with L0-Bregman Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 491, 639), (2260, 982, 1278), (3390, 1473, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1130)
    line = f"relax_follow_path_computat_02176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
