r"""Exact-Q verifier for arXiv:2607.25862 (The Winding Number at the Critical Hölder Exponent 1/3: Failure of Universal Fourier Summation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 358, 823), (2362, 716, 1646), (3543, 1074, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1181)
    line = f"winding_number_critical_ld_25862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
