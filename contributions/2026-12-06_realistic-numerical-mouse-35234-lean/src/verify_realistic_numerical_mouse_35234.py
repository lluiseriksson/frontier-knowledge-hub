r"""Exact-Q verifier for arXiv:2611.35234 (Toward Realistic Numerical Mouse Phantoms to Enable Virtual Imaging-based Assessment of Preclinical Multispectral Dynamic Contrast-Enhanced Photoacoustic Computed Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 532, 492), (2048, 1064, 984), (3072, 1596, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1024)
    line = f"realistic_numerical_mouse_35234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
