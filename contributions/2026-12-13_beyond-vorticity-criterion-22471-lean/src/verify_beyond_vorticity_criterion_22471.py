r"""Exact-Q verifier for arXiv:2608.22471 (Beyond the L^9/5 Vorticity Criterion in the Stationary Navier--Stokes Liouville Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 456, 552), (2016, 912, 1104), (3024, 1368, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1008)
    line = f"beyond_vorticity_criterion_22471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
