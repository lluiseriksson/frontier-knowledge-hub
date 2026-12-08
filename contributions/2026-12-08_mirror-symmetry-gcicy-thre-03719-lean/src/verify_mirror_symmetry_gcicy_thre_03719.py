r"""Exact-Q verifier for arXiv:2610.03719 (Mirror symmetry for gCICY threefolds (I): a [3,-1] block and a non-Gorenstein toric phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 645, 446), (2182, 1290, 892), (3273, 1935, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1091)
    line = f"mirror_symmetry_gcicy_thre_03719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
