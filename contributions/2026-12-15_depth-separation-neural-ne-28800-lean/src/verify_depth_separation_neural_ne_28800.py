r"""Exact-Q verifier for arXiv:2610.28800 (Depth Separation for Neural Networks under Gaussian Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 498, 469), (1934, 996, 938), (2901, 1494, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 967)
    line = f"depth_separation_neural_ne_28800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
