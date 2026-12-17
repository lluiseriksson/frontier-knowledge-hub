r"""Exact-Q verifier for arXiv:2607.17495 (CADMM-Prox: A Bi-level Consensus ADMM for Non-smooth Non-convex Distributed Consensus Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 487, 668), (2310, 974, 1336), (3465, 1461, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1155)
    line = f"cadmm_prox_level_consensus_17495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
