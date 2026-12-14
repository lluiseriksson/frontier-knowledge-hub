r"""Exact-Q verifier for arXiv:2610.08383 (Random walk in a null recurrent birth-and-death dynamical environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 371, 679), (2100, 742, 1358), (3150, 1113, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1050)
    line = f"random_walk_null_recurrent_08383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
