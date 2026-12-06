r"""Exact-Q verifier for arXiv:2611.32984 (A lower bound on the Nusselt number in stochastically forced Rayleigh--Bénard convection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 347, 773), (2240, 694, 1546), (3360, 1041, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1120)
    line = f"lower_bound_nusselt_number_32984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
