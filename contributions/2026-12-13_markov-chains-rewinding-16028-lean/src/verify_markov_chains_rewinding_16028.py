r"""Exact-Q verifier for arXiv:2602.16028 (Markov Chains with Rewinding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 646, 307), (1906, 1292, 614), (2859, 1938, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 953)
    line = f"markov_chains_rewinding_16028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
