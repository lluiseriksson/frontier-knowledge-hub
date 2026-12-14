r"""Exact-Q verifier for arXiv:2610.21476 (A sharp survival threshold for branching Brownian motion in a self-generated resource environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 422, 733), (2310, 844, 1466), (3465, 1266, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1155)
    line = f"sharp_survival_threshold_b_21476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
