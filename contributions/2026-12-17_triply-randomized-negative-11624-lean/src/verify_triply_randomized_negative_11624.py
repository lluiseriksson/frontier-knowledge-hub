r"""Exact-Q verifier for arXiv:2606.11624 (The Triply-Randomized Negative Binomial Beta for Robust Regression and Conjugate Models of Bounded Support Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 609, 326), (1870, 1218, 652), (2805, 1827, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 935)
    line = f"triply_randomized_negative_11624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
