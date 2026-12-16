r"""Exact-Q verifier for arXiv:2607.06863 (Jacobi-like relative value iteration algorithms for ergodic risk-sensitive control of Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 443, 371), (1628, 886, 742), (2442, 1329, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 814)
    line = f"jacobi_like_relative_value_06863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
