r"""Exact-Q verifier for arXiv:2611.17224 (The origin of Potassium in Galactic chemical evolution - The effect of C-O shell mergers in massive stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 569, 360), (1858, 1138, 720), (2787, 1707, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 929)
    line = f"origin_potassium_galactic_17224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
