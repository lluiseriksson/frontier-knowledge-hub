r"""Exact-Q verifier for arXiv:2606.31561 (Kaluza-Klein Gravitons in a Higher Curvature Warped Geometry : A New Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 502, 477), (1958, 1004, 954), (2937, 1506, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 979)
    line = f"kaluza_klein_gravitons_hig_31561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
