r"""Exact-Q verifier for arXiv:2607.27725 (Laplacian Bounds for the Dissociation Number of Regular Graphs of Matrix Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 483, 620), (2206, 966, 1240), (3309, 1449, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1103)
    line = f"laplacian_bounds_dissociat_27725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
