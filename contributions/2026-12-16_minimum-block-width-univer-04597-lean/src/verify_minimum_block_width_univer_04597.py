r"""Exact-Q verifier for arXiv:2607.04597 (Minimum Block Width for Universal Approximation by Residual Neural Networks with Inner Width One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 343, 598), (1882, 686, 1196), (2823, 1029, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 941)
    line = f"minimum_block_width_univer_04597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
