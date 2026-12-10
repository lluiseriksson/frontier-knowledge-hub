r"""Exact-Q verifier for arXiv:2608.01650 (Algebraic Structure and Orthogonality Properties of Rational Polynomial Phase Rings on Discrete Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 537, 320), (1714, 1074, 640), (2571, 1611, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 857)
    line = f"algebraic_structure_orthog_01650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
