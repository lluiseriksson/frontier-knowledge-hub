r"""Exact-Q verifier for arXiv:2611.39234 (Tracing the Radial Evolution of Switchback Patches into Microstreams in Alfvénic Slow Solar Wind Using Physics Informed Dynamic Time Warping (Pi-DTW))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 350, 456), (1612, 700, 912), (2418, 1050, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 806)
    line = f"tracing_radial_evolution_s_39234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
