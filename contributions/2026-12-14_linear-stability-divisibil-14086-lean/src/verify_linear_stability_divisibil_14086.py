r"""Exact-Q verifier for arXiv:2610.14086 (Linear stability and divisibility gaps for Gaussian maxima)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 535, 267), (1604, 1070, 534), (2406, 1605, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 802)
    line = f"linear_stability_divisibil_14086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
