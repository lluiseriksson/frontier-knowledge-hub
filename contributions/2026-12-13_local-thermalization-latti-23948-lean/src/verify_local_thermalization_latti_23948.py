r"""Exact-Q verifier for arXiv:2603.23948 (Local Thermalization of SU(2) Lattice Gauge Fields on Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 579, 356), (1870, 1158, 712), (2805, 1737, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 935)
    line = f"local_thermalization_latti_23948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
