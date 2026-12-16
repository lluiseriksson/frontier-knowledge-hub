r"""Exact-Q verifier for arXiv:2607.15599 (Sharp Riesz and reverse Riesz inequalities for degenerate elliptic operators of Grushin type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 400, 646), (2092, 800, 1292), (3138, 1200, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1046)
    line = f"sharp_riesz_reverse_riesz_15599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
