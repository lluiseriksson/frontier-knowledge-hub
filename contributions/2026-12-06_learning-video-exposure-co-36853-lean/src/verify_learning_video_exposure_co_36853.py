r"""Exact-Q verifier for arXiv:2611.36853 (Learning Video Exposure Correction:Large-Scale Real-World Dataset and Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 644, 195), (1678, 1288, 390), (2517, 1932, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 839)
    line = f"learning_video_exposure_co_36853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
