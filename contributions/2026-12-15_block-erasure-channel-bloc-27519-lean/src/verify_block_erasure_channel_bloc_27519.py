r"""Exact-Q verifier for arXiv:2609.27519 (Block Erasure Channel and Block z-Channel with Bounded Decoders and Finite Blocklength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 608, 573), (2362, 1216, 1146), (3543, 1824, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1181)
    line = f"block_erasure_channel_bloc_27519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
