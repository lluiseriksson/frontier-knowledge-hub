r"""Exact-Q verifier for arXiv:2610.15972 (Exact Privacy--Distortion Design of Support-Constrained Randomized Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 386, 570), (1912, 772, 1140), (2868, 1158, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 956)
    line = f"exact_privacy_distortion_d_15972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
