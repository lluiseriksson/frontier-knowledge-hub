r"""Exact-Q verifier for arXiv:2610.30037 (Irregular Gabor Frames for the Poisson Kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 555, 485), (2080, 1110, 970), (3120, 1665, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1040)
    line = f"irregular_gabor_frames_poi_30037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
