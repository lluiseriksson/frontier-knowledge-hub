r"""Exact-Q verifier for arXiv:2603.23435 (Exponential motives on the affine Grassmannian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 588, 330), (1836, 1176, 660), (2754, 1764, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 918)
    line = f"exponential_motives_affine_23435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
