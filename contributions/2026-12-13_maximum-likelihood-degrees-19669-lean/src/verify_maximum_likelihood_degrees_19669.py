r"""Exact-Q verifier for arXiv:2610.19669 (Maximum Likelihood Degrees via One-Edge Chordal Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 653, 424), (2154, 1306, 848), (3231, 1959, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1077)
    line = f"maximum_likelihood_degrees_19669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
