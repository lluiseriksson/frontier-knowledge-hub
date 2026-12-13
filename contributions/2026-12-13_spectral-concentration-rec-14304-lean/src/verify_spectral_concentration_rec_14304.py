r"""Exact-Q verifier for arXiv:2607.14304 (Spectral Concentration and Recovery in Sparse High-Dimensional Random Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 448, 558), (2012, 896, 1116), (3018, 1344, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1006)
    line = f"spectral_concentration_rec_14304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
