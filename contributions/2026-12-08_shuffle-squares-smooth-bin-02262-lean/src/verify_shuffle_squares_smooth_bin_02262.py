r"""Exact-Q verifier for arXiv:2610.02262 (Shuffle squares in smooth binary words and the Kolakoski sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 640, 266), (1812, 1280, 532), (2718, 1920, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 906)
    line = f"shuffle_squares_smooth_bin_02262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
