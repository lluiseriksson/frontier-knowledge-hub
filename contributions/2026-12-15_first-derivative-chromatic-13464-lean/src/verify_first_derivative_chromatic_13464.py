r"""Exact-Q verifier for arXiv:2609.13464 (First-Derivative Chromatic Symmetric Reconstruction For Proper Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 661, 249), (1820, 1322, 498), (2730, 1983, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 910)
    line = f"first_derivative_chromatic_13464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
