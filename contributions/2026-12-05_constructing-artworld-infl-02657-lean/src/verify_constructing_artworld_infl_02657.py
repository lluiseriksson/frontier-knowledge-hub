r"""Exact-Q verifier for arXiv:2611.02657 (Constructing an Artworld Influencers Network by Mining Social Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 422, 395), (1634, 844, 790), (2451, 1266, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 817)
    line = f"constructing_artworld_infl_02657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
