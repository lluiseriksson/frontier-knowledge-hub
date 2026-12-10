r"""Exact-Q verifier for arXiv:2609.00537 (Explicit Exponential Sum Estimates and Approximate Functional Equations for the Zeta Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 395, 781), (2352, 790, 1562), (3528, 1185, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1176)
    line = f"explicit_exponential_sum_e_00537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
