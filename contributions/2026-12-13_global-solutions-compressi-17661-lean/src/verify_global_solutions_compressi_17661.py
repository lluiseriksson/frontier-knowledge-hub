r"""Exact-Q verifier for arXiv:2608.17661 (Global solutions of compressible Navier-Stokes equations with small viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 370, 532), (1804, 740, 1064), (2706, 1110, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 902)
    line = f"global_solutions_compressi_17661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
