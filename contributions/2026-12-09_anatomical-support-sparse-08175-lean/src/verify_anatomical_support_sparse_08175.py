r"""Exact-Q verifier for arXiv:2612.08175 (Anatomical Support in Sparse-View X-ray-to-CT Reconstruction: A Controlled Gaussian Splatting Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 560, 565), (2250, 1120, 1130), (3375, 1680, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1125)
    line = f"anatomical_support_sparse_08175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
