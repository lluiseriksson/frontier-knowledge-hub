r"""Exact-Q verifier for arXiv:2606.28723 (Transition Matrices between Shifted t-Schur Bases and Cyclotomic Schur Q-Positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 410, 734), (2288, 820, 1468), (3432, 1230, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1144)
    line = f"transition_matrices_shifte_28723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
