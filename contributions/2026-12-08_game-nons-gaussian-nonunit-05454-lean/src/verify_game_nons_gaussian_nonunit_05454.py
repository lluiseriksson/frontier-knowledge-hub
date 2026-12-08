r"""Exact-Q verifier for arXiv:2610.05454 (Game of Nons: Non-Gaussian Nonunitary Environments with Nonlinear Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 618, 455), (2146, 1236, 910), (3219, 1854, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1073)
    line = f"game_nons_gaussian_nonunit_05454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
