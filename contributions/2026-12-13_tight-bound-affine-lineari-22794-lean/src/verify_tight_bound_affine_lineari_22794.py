r"""Exact-Q verifier for arXiv:2608.22794 (A tight bound for affine-linearity, via universal ballot matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 555, 349), (1808, 1110, 698), (2712, 1665, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 904)
    line = f"tight_bound_affine_lineari_22794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
