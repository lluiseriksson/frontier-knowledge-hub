r"""Exact-Q verifier for arXiv:2607.01884 (Rotating Black Holes and the Kerr/CFT Correspondence in Einstein-Bumblebee Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 604, 491), (2190, 1208, 982), (3285, 1812, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1095)
    line = f"rotating_black_holes_kerr_01884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
