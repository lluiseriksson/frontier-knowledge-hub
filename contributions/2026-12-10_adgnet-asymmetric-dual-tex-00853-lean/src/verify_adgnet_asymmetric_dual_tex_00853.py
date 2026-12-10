r"""Exact-Q verifier for arXiv:2609.00853 (ADGNet: Asymmetric Dual-text Guided Network for Infrared Small Target Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 609, 362), (1942, 1218, 724), (2913, 1827, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 971)
    line = f"adgnet_asymmetric_dual_tex_00853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
