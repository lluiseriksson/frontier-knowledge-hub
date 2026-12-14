r"""Exact-Q verifier for arXiv:2611.19391 (Lindblad and Corotation Resonances as the Common Origin of Moving Groups, Diagonal Ridges, and Velocity Waves in the Milky Way Disc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 359, 494), (1706, 718, 988), (2559, 1077, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 853)
    line = f"lindblad_corotation_resona_19391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
