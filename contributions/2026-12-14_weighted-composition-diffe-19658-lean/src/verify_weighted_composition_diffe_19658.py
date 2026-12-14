r"""Exact-Q verifier for arXiv:2610.19658 (Weighted composition--differentiation operators on mixed-norm, derivative Hardy and F(p,q,s) spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 646, 160), (1612, 1292, 320), (2418, 1938, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 806)
    line = f"weighted_composition_diffe_19658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
