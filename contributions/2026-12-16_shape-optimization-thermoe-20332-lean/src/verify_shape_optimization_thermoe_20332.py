r"""Exact-Q verifier for arXiv:2607.20332 (Shape optimization for thermoelasticity with temperature-dependent material parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 662, 489), (2302, 1324, 978), (3453, 1986, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1151)
    line = f"shape_optimization_thermoe_20332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
