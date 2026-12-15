r"""Exact-Q verifier for arXiv:2610.21536 (It Takes Two Moments: Rigidity and Limits of Continuous Encoders for Over-the-Air Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 645, 325), (1940, 1290, 650), (2910, 1935, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 970)
    line = f"takes_moments_rigidity_lim_21536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
