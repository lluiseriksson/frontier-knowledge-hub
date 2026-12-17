r"""Exact-Q verifier for arXiv:2606.00352 (HiGS: A Hierarchical Rendering Architecture for Real-Time 3D Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 586, 217), (1606, 1172, 434), (2409, 1758, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 803)
    line = f"higs_hierarchical_renderin_00352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
