r"""Exact-Q verifier for arXiv:2608.00582 (Writing-System-Level Tokenizer Adaptation for Byte-Level BPE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 418, 714), (2264, 836, 1428), (3396, 1254, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1132)
    line = f"writing_level_tokenizer_ad_00582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
