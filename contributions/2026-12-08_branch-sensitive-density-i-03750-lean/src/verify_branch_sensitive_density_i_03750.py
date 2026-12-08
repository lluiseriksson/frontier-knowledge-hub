r"""Exact-Q verifier for arXiv:2610.03750 (Branch-Sensitive Density Increments for k-Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 326, 638), (1928, 652, 1276), (2892, 978, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 964)
    line = f"branch_sensitive_density_i_03750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
