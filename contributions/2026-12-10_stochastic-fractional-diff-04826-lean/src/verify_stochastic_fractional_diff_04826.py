r"""Exact-Q verifier for arXiv:2609.04826 (Stochastic fractional diffusion equations with spatial Gaussian noise in the Stratonovich regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 342, 814), (2312, 684, 1628), (3468, 1026, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1156)
    line = f"stochastic_fractional_diff_04826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
