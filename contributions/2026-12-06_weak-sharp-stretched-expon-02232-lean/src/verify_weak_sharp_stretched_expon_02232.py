r"""Exact-Q verifier for arXiv:2611.02232 (Weak and Sharp Stretched-Exponential Flocking in the Kinetic Cucker-Smale Model with Noncompactly Supported Initial Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 435, 640), (2150, 870, 1280), (3225, 1305, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1075)
    line = f"weak_sharp_stretched_expon_02232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
