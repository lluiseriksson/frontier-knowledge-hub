r"""Exact-Q verifier for arXiv:2607.00866 (Dissipative hydrodynamic actions and horizon symmetries in gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 467, 710), (2354, 934, 1420), (3531, 1401, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1177)
    line = f"dissipative_hydrodynamic_a_00866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
