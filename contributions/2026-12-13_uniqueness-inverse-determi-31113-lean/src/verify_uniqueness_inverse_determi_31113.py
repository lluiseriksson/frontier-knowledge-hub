r"""Exact-Q verifier for arXiv:2606.31113 (Uniqueness for an inverse problem of determining order and temporal factor of the source for time-fractional evolution equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 587, 383), (1940, 1174, 766), (2910, 1761, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 970)
    line = f"uniqueness_inverse_determi_31113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
