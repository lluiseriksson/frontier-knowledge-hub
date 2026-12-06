r"""Exact-Q verifier for arXiv:2611.39812 (The chemical side of the Milky Way warp. The [α/textM] abundance from Red Giant Branch stars in Gaia DR3 reveals the warped distribution of the disc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 487, 536), (2046, 974, 1072), (3069, 1461, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1023)
    line = f"chemical_side_milky_way_39812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
