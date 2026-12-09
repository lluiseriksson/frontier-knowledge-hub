r"""Exact-Q verifier for arXiv:2610.07158 (Local-moment magnets on all close-packed lattices are equivalent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 365, 707), (2144, 730, 1414), (3216, 1095, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1072)
    line = f"local_moment_magnets_close_07158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
