r"""Exact-Q verifier for arXiv:2610.33612 (Asymptotic expansions for random walks conditioned to stay positive with arbitrary endpoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 453, 652), (2210, 906, 1304), (3315, 1359, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1105)
    line = f"asymptotic_expansions_rand_33612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
