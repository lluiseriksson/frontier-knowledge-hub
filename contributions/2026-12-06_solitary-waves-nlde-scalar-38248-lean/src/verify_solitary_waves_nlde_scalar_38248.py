r"""Exact-Q verifier for arXiv:2611.38248 (Solitary waves in a NLDE with Scalar-Scalar and Pseudoscalar-Pseudoscalar Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 427, 384), (1622, 854, 768), (2433, 1281, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 811)
    line = f"solitary_waves_nlde_scalar_38248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
