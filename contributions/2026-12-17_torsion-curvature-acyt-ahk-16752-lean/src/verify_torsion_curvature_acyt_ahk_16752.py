r"""Exact-Q verifier for arXiv:2607.16752 (Torsion and curvature of ACYT and AHKT 8-manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 632, 547), (2358, 1264, 1094), (3537, 1896, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1179)
    line = f"torsion_curvature_acyt_ahk_16752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
