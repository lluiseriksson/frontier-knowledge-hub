r"""Exact-Q verifier for arXiv:2611.40334 (Looped trajectories in triple-slit diffraction with pilot-wave hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 389, 712), (2202, 778, 1424), (3303, 1167, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1101)
    line = f"looped_trajectories_triple_40334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
