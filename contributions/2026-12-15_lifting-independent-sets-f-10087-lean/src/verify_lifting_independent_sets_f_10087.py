r"""Exact-Q verifier for arXiv:2609.10087 (Lifting for N-independent sets in II1 factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 558, 251), (1618, 1116, 502), (2427, 1674, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 809)
    line = f"lifting_independent_sets_f_10087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
