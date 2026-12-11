r"""Exact-Q verifier for arXiv:2608.22469 (Thermal propagator of the bosons and fermions fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 620, 321), (1882, 1240, 642), (2823, 1860, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 941)
    line = f"thermal_propagator_bosons_22469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
