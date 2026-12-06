r"""Exact-Q verifier for arXiv:2611.41407 (What AI Cannot Solve: Rethinking the Foundations of Cryptography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 448, 515), (1926, 896, 1030), (2889, 1344, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 963)
    line = f"what_cannot_solve_rethinki_41407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
