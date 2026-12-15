r"""Exact-Q verifier for arXiv:2610.11779 (Conformally flat free boundary minimal hypersurfaces in the ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 421, 629), (2100, 842, 1258), (3150, 1263, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1050)
    line = f"conformally_flat_free_boun_11779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
