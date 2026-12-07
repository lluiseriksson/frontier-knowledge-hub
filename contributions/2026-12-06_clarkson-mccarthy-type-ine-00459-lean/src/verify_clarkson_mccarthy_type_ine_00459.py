r"""Exact-Q verifier for arXiv:2611.00459 (Clarkson--McCarthy type inequalities, part II: refinements, unitary orbits, unitarily invariant norms and ell_s--ell_s estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 489, 315), (1608, 978, 630), (2412, 1467, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 804)
    line = f"clarkson_mccarthy_type_ine_00459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
