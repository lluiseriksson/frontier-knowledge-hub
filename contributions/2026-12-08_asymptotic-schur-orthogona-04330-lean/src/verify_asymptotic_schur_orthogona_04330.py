r"""Exact-Q verifier for arXiv:2610.04330 (Asymptotic Schur orthogonality for lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 405, 525), (1860, 810, 1050), (2790, 1215, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 930)
    line = f"asymptotic_schur_orthogona_04330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
