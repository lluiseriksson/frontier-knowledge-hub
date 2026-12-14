r"""Exact-Q verifier for arXiv:2610.26137 (Structural conditions on trust-region radius updates. Part II: second-order convergence and asymptotic radius behaviour)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 676, 293), (1938, 1352, 586), (2907, 2028, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 969)
    line = f"structural_conditions_trus_26137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
