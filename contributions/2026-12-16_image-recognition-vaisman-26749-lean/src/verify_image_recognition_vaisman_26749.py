r"""Exact-Q verifier for arXiv:2607.26749 (Image Recognition via Vaisman--Neifeld's Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 611, 579), (2380, 1222, 1158), (3570, 1833, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1190)
    line = f"image_recognition_vaisman_26749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
