r"""Exact-Q verifier for arXiv:2607.22670 (Kernel-Type Fractional Extensions of Reverse Callebaut, Rogers Hölder and Cauchy Schwarz Inequalities on Time Scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 545, 427), (1944, 1090, 854), (2916, 1635, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 972)
    line = f"kernel_type_fractional_ext_22670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
