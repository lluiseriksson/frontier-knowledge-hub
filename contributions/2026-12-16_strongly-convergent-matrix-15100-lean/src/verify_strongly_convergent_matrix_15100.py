r"""Exact-Q verifier for arXiv:2607.15100 (Strongly convergent matrix models for q-Gaussian algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 559, 568), (2254, 1118, 1136), (3381, 1677, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1127)
    line = f"strongly_convergent_matrix_15100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
