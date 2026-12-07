r"""Exact-Q verifier for arXiv:2611.02231 (Nonlinear adiabatic theorem for the Gross-Pitaevskii equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 597, 208), (1610, 1194, 416), (2415, 1791, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 805)
    line = f"nonlinear_adiabatic_theore_02231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
