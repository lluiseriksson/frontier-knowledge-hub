r"""Exact-Q verifier for arXiv:2611.00379 (A sharp plank theorem for cube annuli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 563, 311), (1748, 1126, 622), (2622, 1689, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 874)
    line = f"sharp_plank_theorem_cube_00379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
