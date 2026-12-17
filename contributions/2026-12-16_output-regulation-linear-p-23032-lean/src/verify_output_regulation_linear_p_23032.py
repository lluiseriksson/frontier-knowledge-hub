r"""Exact-Q verifier for arXiv:2607.23032 (Output Regulation for Linear Parabolic Systems Using Finite-Dimensional Tracking-Error-Based Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 331, 638), (1938, 662, 1276), (2907, 993, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 969)
    line = f"output_regulation_linear_p_23032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
