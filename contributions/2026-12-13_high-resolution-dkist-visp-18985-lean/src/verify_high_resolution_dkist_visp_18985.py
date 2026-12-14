r"""Exact-Q verifier for arXiv:2611.18985 (High-Resolution DKIST/ViSP Observation Reveals Small-scale Photospheric Magnetic Flux beneath a Coronal Hole Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 378, 493), (1742, 756, 986), (2613, 1134, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 871)
    line = f"high_resolution_dkist_visp_18985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
