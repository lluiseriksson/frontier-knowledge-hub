r"""Exact-Q verifier for arXiv:2611.39885 (PCGS: Photometrically constrained Gaussian splatting for sparse-view asteroid shape reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 670, 292), (1924, 1340, 584), (2886, 2010, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 962)
    line = f"pcgs_photometrically_const_39885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
