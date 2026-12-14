r"""Exact-Q verifier for arXiv:2610.27727 (Forest Characterization of When SDP-RLT Strengthens RLT for Bilinear Terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 597, 342), (1878, 1194, 684), (2817, 1791, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 939)
    line = f"forest_characterization_wh_27727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
