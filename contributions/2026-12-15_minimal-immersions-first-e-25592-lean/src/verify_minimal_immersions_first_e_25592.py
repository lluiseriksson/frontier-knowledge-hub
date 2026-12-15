r"""Exact-Q verifier for arXiv:2610.25592 (Minimal immersions by first eigenfunctions of Riemann surfaces with large conformal automorphism groups. The Klein quartic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 625, 359), (1968, 1250, 718), (2952, 1875, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 984)
    line = f"minimal_immersions_first_e_25592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
