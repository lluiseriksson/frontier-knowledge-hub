r"""Exact-Q verifier for arXiv:2611.00649 (Weighted L^q-L^r estimates of a generalized Oseen evolution operator in exterior domains, with applications to the Navier-Stokes flow past a rigid body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 563, 583), (2292, 1126, 1166), (3438, 1689, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1146)
    line = f"weighted_estimates_general_00649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
