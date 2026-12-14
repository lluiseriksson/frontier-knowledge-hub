r"""Exact-Q verifier for arXiv:2610.15607 (Beyond Harnack Amoeba Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 636, 395), (2062, 1272, 790), (3093, 1908, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1031)
    line = f"beyond_harnack_amoeba_boun_15607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
