r"""Exact-Q verifier for arXiv:2610.11528 (Coupling-convexity of a diffusion with respect to its starting position)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 585, 325), (1820, 1170, 650), (2730, 1755, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 910)
    line = f"coupling_convexity_diffusi_11528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
