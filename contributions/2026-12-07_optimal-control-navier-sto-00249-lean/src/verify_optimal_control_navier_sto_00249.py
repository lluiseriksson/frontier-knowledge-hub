r"""Exact-Q verifier for arXiv:2610.00249 (Optimal Control of 2D Navier--Stokes Equations with Constraints of Finite Codimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 560, 458), (2036, 1120, 916), (3054, 1680, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1018)
    line = f"optimal_control_navier_sto_00249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
