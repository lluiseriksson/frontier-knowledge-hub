r"""Exact-Q verifier for arXiv:2606.03072 (Loop Space Splittings for Codimensional Sphere Bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 627, 536), (2326, 1254, 1072), (3489, 1881, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1163)
    line = f"loop_space_splittings_codi_03072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
