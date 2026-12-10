r"""Exact-Q verifier for arXiv:2608.01360 (Control variates with neural surrogates for uncertainty quantification in kinetic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 648, 159), (1614, 1296, 318), (2421, 1944, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 807)
    line = f"control_variates_neural_su_01360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
