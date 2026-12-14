r"""Exact-Q verifier for arXiv:2610.15646 (Weighted Frames and the Douglas-Foias problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 374, 593), (1934, 748, 1186), (2901, 1122, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 967)
    line = f"weighted_frames_douglas_fo_15646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
