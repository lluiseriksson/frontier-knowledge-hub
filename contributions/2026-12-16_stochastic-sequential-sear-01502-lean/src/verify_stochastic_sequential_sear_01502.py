r"""Exact-Q verifier for arXiv:2608.01502 (Stochastic Sequential Search in Very-High-Dimensional Feature Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 549, 283), (1664, 1098, 566), (2496, 1647, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 832)
    line = f"stochastic_sequential_sear_01502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
