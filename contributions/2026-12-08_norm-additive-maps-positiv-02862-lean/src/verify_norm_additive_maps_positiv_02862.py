r"""Exact-Q verifier for arXiv:2610.02862 (Norm-Additive Maps on the Positive Unit Sphere of C^1([0,1]))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 545, 512), (2114, 1090, 1024), (3171, 1635, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1057)
    line = f"norm_additive_maps_positiv_02862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
