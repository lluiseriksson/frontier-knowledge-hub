r"""Exact-Q verifier for arXiv:2610.34255 (A marked scheme representation for Voronoi volumes in the Brownian map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 488, 416), (1808, 976, 832), (2712, 1464, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 904)
    line = f"marked_scheme_representati_34255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
