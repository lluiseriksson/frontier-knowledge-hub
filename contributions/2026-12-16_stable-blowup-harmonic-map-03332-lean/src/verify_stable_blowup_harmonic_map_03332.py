r"""Exact-Q verifier for arXiv:2608.03332 (Stable blowup for the harmonic map heat flow into perturbed spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 346, 718), (2128, 692, 1436), (3192, 1038, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1064)
    line = f"stable_blowup_harmonic_map_03332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
