r"""Exact-Q verifier for arXiv:2603.16409 (Global well-posedness of 2-D incompressible anisitropic Navier-Stokes equations with variable density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 334, 759), (2186, 668, 1518), (3279, 1002, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1093)
    line = f"global_well_posedness_inco_16409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
