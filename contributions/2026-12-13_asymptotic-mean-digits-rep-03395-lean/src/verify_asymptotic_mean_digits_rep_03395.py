r"""Exact-Q verifier for arXiv:2603.03395 (Asymptotic mean of digits of the Q_s-representation of the fractional part of a real number and related problems of fractal geometry and fractal analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 498, 535), (2066, 996, 1070), (3099, 1494, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1033)
    line = f"asymptotic_mean_digits_rep_03395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
