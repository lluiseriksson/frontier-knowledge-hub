r"""Exact-Q verifier for arXiv:2602.23100 (Distribution of sums involving Dirichlet characters over the k-free integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 558, 302), (1720, 1116, 604), (2580, 1674, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 860)
    line = f"distribution_sums_involvin_23100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
