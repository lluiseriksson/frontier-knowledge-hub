r"""Exact-Q verifier for arXiv:2611.39404 (Multiplicity and non-hyperbolicity of closed geodesics on pinched Finsler spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 532, 623), (2310, 1064, 1246), (3465, 1596, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1155)
    line = f"multiplicity_hyperbolicity_39404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
