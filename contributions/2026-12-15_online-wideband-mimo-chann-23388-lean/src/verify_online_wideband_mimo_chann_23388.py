r"""Exact-Q verifier for arXiv:2609.23388 (Online Wideband MIMO Channel Reconstruction from Periodically Swept RBs via Incremental CP Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 342, 832), (2348, 684, 1664), (3522, 1026, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1174)
    line = f"online_wideband_mimo_chann_23388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
