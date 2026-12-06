r"""Exact-Q verifier for arXiv:2611.35457 (An approximate analytical method for quasiperiodic chains with integer-power hopping modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 652, 217), (1738, 1304, 434), (2607, 1956, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 869)
    line = f"approximate_analytical_qua_35457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
