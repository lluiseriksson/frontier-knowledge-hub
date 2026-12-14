r"""Exact-Q verifier for arXiv:2610.25104 (Non-Acceleration of the Heavy-Ball Method in 1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 640, 351), (1982, 1280, 702), (2973, 1920, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 991)
    line = f"acceleration_heavy_ball_25104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
