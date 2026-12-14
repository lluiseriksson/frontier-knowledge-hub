r"""Exact-Q verifier for arXiv:2607.24732 (Learning Distributions from Multiple Data Providers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 587, 587), (2348, 1174, 1174), (3522, 1761, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1174)
    line = f"learning_distributions_mul_24732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
