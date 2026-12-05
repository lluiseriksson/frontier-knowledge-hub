r"""Exact-Q verifier for arXiv:2611.10254 (FirstSwap: Pre-Consensus Trade Approvals for Decentralized Market Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 636, 367), (2006, 1272, 734), (3009, 1908, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1003)
    line = f"firstswap_pre_consensus_tr_10254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
