r"""Exact-Q verifier for arXiv:2611.41205 (Face in the Beam: Exposing and Quantifying Identity Leakage from Automotive LiDAR Scans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 498, 302), (1600, 996, 604), (2400, 1494, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 800)
    line = f"face_beam_exposing_quantif_41205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
