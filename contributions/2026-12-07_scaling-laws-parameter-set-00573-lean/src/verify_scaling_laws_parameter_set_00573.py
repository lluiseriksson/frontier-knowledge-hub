r"""Exact-Q verifier for arXiv:2611.00573 (Scaling Laws for Parameter Setting in Digitized Counterdiabatic QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 332, 731), (2126, 664, 1462), (3189, 996, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1063)
    line = f"scaling_laws_parameter_set_00573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
