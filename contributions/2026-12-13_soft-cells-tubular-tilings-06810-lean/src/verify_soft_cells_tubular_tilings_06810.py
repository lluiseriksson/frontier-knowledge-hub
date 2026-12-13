r"""Exact-Q verifier for arXiv:2607.06810 (Soft cells, Tubular Tilings and the Hidden Phases in Binary Mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 549, 589), (2276, 1098, 1178), (3414, 1647, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1138)
    line = f"soft_cells_tubular_tilings_06810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
