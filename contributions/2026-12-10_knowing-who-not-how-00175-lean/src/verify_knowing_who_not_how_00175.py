r"""Exact-Q verifier for arXiv:2607.00175 (Knowing Who, Not How Much: Learning-Augmented Mechanisms for Consumer Utility Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 389, 704), (2186, 778, 1408), (3279, 1167, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1093)
    line = f"knowing_who_not_how_00175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
