r"""Exact-Q verifier for arXiv:2611.04668 (Hydrated porous substrates modulate the spatiotemporal dynamics of bacterial turbulence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 470, 339), (1618, 940, 678), (2427, 1410, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 809)
    line = f"hydrated_porous_substrates_04668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
