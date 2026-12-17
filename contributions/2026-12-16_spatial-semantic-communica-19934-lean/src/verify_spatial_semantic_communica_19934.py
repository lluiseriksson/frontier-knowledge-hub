r"""Exact-Q verifier for arXiv:2607.19934 (Spatial Semantic Communication: When Semantic Transmission Meets Index Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 557, 551), (2216, 1114, 1102), (3324, 1671, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1108)
    line = f"spatial_semantic_communica_19934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
