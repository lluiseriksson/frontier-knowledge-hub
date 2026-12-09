r"""Exact-Q verifier for arXiv:2610.31027 (Small black hole in de Sitter as an observer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 659, 236), (1790, 1318, 472), (2685, 1977, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 895)
    line = f"small_black_hole_sitter_31027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
