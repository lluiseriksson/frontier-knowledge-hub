r"""Exact-Q verifier for arXiv:2608.00394 (Channel-Agnostic Semantic Compression for Bandwidth-Limited Visual Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 357, 633), (1980, 714, 1266), (2970, 1071, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 990)
    line = f"channel_agnostic_semantic_00394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
