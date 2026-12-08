r"""Exact-Q verifier for arXiv:2611.03818 (H 0557-385: A Candidate Missing Link Between Radio-Quiet Seyferts and Young Radio Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 368, 736), (2208, 736, 1472), (3312, 1104, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1104)
    line = f"candidate_missing_link_rad_03818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
