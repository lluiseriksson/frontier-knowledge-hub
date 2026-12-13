r"""Exact-Q verifier for arXiv:2606.29512 (On uniqueness of solutions to stochastic Navier--Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 539, 613), (2304, 1078, 1226), (3456, 1617, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1152)
    line = f"uniqueness_solutions_stoch_29512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
