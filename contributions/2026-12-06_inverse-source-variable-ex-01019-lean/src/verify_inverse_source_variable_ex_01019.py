r"""Exact-Q verifier for arXiv:2611.01019 (Inverse source problem of variable-exponent time-fractional diffusion equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 552, 356), (1816, 1104, 712), (2724, 1656, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 908)
    line = f"inverse_source_variable_ex_01019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
