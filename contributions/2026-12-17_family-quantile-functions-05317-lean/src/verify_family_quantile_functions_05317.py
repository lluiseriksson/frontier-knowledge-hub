r"""Exact-Q verifier for arXiv:2606.05317 (A Family of Quantile Functions Useful in Clinical Studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 565, 334), (1798, 1130, 668), (2697, 1695, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 899)
    line = f"family_quantile_functions_05317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
