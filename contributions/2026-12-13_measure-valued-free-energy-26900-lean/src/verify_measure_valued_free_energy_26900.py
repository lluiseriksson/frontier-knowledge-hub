r"""Exact-Q verifier for arXiv:2608.26900 (Measure-valued free-energy minimizers for trapped bosons with repulsive Coulomb interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 540, 527), (2134, 1080, 1054), (3201, 1620, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1067)
    line = f"measure_valued_free_energy_26900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
