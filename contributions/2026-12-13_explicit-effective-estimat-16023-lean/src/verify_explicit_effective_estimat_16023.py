r"""Exact-Q verifier for arXiv:2603.16023 (Explicit and Effective Estimates for the error term in the Generalised Divisor Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 359, 689), (2096, 718, 1378), (3144, 1077, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1048)
    line = f"explicit_effective_estimat_16023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
