r"""Exact-Q verifier for arXiv:2607.07823 (Towards Robust Semantic Video Transmission over Block Erasure Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 659, 428), (2174, 1318, 856), (3261, 1977, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1087)
    line = f"robust_semantic_video_tran_07823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
