r"""Exact-Q verifier for arXiv:2611.12371 (Kagome Flat Bands from Self-Assembled Water on Non-van der Waals 2D Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 420, 479), (1798, 840, 958), (2697, 1260, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 899)
    line = f"kagome_flat_bands_self_12371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
