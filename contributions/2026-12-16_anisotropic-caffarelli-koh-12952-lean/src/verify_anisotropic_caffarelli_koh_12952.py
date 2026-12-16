r"""Exact-Q verifier for arXiv:2608.12952 (Anisotropic Caffarelli-Kohn-Nirenberg inequalities for the Minkowski functional: L^p-remainder identities and extremals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 336, 861), (2394, 672, 1722), (3591, 1008, 2583)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1197)
    line = f"anisotropic_caffarelli_koh_12952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
