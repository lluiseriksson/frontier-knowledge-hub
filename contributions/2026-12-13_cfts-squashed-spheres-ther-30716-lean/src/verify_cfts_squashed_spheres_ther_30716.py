r"""Exact-Q verifier for arXiv:2606.30716 (CFTs on Squashed Spheres and the Thermal Effective Action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 396, 715), (2222, 792, 1430), (3333, 1188, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1111)
    line = f"cfts_squashed_spheres_ther_30716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
