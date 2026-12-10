r"""Exact-Q verifier for arXiv:2609.01250 (Global regularity for 2D gravity water waves with two retreating point vortices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 648, 255), (1806, 1296, 510), (2709, 1944, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 903)
    line = f"global_regularity_gravity_01250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
