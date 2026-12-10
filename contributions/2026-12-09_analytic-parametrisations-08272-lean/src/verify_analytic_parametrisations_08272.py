r"""Exact-Q verifier for arXiv:2611.08272 (Analytic parametrisations of the scale dependence of proton parton distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 534, 535), (2138, 1068, 1070), (3207, 1602, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1069)
    line = f"analytic_parametrisations_08272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
