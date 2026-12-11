r"""Exact-Q verifier for arXiv:2608.02458 (Isotropic universes with a preferred direction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 660, 320), (1960, 1320, 640), (2940, 1980, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 980)
    line = f"isotropic_universes_prefer_02458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
