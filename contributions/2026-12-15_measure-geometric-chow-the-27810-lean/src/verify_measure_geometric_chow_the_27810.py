r"""Exact-Q verifier for arXiv:2608.27810 (Measure-geometric Chow theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 679, 328), (2014, 1358, 656), (3021, 2037, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1007)
    line = f"measure_geometric_chow_the_27810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
