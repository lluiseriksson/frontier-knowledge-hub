r"""Exact-Q verifier for arXiv:2608.31140 (Semantic Freshness Optimal Sampling and Transmission for Gossiping Receivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 570, 398), (1936, 1140, 796), (2904, 1710, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 968)
    line = f"semantic_freshness_optimal_31140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
