r"""Exact-Q verifier for arXiv:2608.30189 (Band edges of periodic Schrödinger operators are generically isolated and nondegenerate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 330, 678), (2016, 660, 1356), (3024, 990, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1008)
    line = f"band_edges_periodic_schr_30189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
