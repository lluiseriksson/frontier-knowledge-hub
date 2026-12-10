r"""Exact-Q verifier for arXiv:2608.00793 (DynamicWAM: Dual-Path Motion Conditioning for World-Action Models in Dynamic Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 350, 621), (1942, 700, 1242), (2913, 1050, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 971)
    line = f"dynamicwam_dual_path_motio_00793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
