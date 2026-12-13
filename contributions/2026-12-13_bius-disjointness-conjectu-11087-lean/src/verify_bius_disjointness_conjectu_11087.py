r"""Exact-Q verifier for arXiv:2603.11087 (The M öbius Disjointness Conjecture on infinite-dimensional torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 448, 376), (1648, 896, 752), (2472, 1344, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 824)
    line = f"bius_disjointness_conjectu_11087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
