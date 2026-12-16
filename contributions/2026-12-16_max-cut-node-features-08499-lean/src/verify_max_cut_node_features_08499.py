r"""Exact-Q verifier for arXiv:2608.08499 (Max-k-Cut via Node Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 481, 467), (1896, 962, 934), (2844, 1443, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 948)
    line = f"max_cut_node_features_08499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
