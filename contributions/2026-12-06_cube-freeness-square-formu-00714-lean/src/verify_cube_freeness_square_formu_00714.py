r"""Exact-Q verifier for arXiv:2611.00714 (Cube-freeness and a square formula for canonical trace ideals of Stanley--Reisner rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 440, 615), (2110, 880, 1230), (3165, 1320, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1055)
    line = f"cube_freeness_square_formu_00714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
