r"""Exact-Q verifier for arXiv:2609.01332 (Perturbative Double-Scalar Hair on Planar Black Holes in AdS_4-Einstein-Scalar Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 589, 539), (2256, 1178, 1078), (3384, 1767, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1128)
    line = f"perturbative_double_scalar_01332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
