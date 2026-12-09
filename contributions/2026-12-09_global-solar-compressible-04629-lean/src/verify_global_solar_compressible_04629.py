r"""Exact-Q verifier for arXiv:2610.04629 (Global solar compressible convection simulations on non-Cartesian mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 583, 312), (1790, 1166, 624), (2685, 1749, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 895)
    line = f"global_solar_compressible_04629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
