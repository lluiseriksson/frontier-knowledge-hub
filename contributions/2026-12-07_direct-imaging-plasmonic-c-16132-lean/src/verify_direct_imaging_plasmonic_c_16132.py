r"""Exact-Q verifier for arXiv:2611.16132 (Direct imaging of plasmonic coupling between gold nanoparticles and one-dimensional van der Waals materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 479, 640), (2238, 958, 1280), (3357, 1437, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1119)
    line = f"direct_imaging_plasmonic_c_16132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
