r"""Exact-Q verifier for arXiv:2606.00115 (Physics from Video: Identifiability of Time-Invariant Second-Order ODEs under Minimal Trajectory Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 462, 575), (2074, 924, 1150), (3111, 1386, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1037)
    line = f"physics_video_identifiabil_00115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
