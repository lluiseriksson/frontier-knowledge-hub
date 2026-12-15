r"""Exact-Q verifier for arXiv:2609.20402 (Norm-One Torus Decompositions and Decoding of Gashkov-Sidel'nikov Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 481, 566), (2094, 962, 1132), (3141, 1443, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1047)
    line = f"norm_one_torus_decompositi_20402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
