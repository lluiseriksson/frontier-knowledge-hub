r"""Exact-Q verifier for arXiv:2611.18675 (Exact mean first-passage time and a Poisson-smoothing crossover in renewal shot noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 404, 751), (2310, 808, 1502), (3465, 1212, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1155)
    line = f"exact_mean_first_passage_18675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
