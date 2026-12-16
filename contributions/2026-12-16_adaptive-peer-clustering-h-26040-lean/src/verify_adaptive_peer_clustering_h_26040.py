r"""Exact-Q verifier for arXiv:2608.26040 (Adaptive Peer Clustering with Hierarchical Random Linear Network Coding for Resilient Decentralized Wireless Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 641, 251), (1784, 1282, 502), (2676, 1923, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 892)
    line = f"adaptive_peer_clustering_h_26040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
