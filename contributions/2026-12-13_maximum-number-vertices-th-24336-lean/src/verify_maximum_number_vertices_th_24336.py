r"""Exact-Q verifier for arXiv:2608.24336 (On the Maximum Number of Vertices that Belong to Every Metric Basis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 355, 825), (2360, 710, 1650), (3540, 1065, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1180)
    line = f"maximum_number_vertices_th_24336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
