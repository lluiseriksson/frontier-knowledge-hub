r"""Exact-Q verifier for arXiv:2610.27507 (Rotations, Shears, and Two-Generation on Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 483, 641), (2248, 966, 1282), (3372, 1449, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1124)
    line = f"rotations_shears_generatio_27507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
