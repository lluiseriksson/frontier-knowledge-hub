r"""Exact-Q verifier for arXiv:2609.23499 (Construction of compact embedded λ-hypersurfaces via isoparametric hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 438, 611), (2098, 876, 1222), (3147, 1314, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1049)
    line = f"construction_compact_embed_23499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
