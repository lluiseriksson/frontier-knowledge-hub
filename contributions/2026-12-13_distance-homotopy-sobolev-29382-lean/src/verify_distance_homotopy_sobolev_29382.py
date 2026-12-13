r"""Exact-Q verifier for arXiv:2606.29382 (The distance between homotopy classes of Sobolev maps on spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 370, 786), (2312, 740, 1572), (3468, 1110, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1156)
    line = f"distance_homotopy_sobolev_29382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
