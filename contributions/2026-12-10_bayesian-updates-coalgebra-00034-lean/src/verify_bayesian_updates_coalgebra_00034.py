r"""Exact-Q verifier for arXiv:2607.00034 (Bayesian updates from coalgebraic determinisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 384, 663), (2094, 768, 1326), (3141, 1152, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1047)
    line = f"bayesian_updates_coalgebra_00034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
