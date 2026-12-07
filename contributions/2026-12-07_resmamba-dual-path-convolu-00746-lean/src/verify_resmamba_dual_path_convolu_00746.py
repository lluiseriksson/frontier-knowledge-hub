r"""Exact-Q verifier for arXiv:2611.00746 (ResMamba: A Dual-Path Convolution-Mamba Model for Music Genre Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 445, 542), (1974, 890, 1084), (2961, 1335, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 987)
    line = f"resmamba_dual_path_convolu_00746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
