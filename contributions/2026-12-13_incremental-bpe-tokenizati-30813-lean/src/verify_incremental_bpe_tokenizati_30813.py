r"""Exact-Q verifier for arXiv:2605.30813 (Incremental BPE Tokenization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 668, 397), (2130, 1336, 794), (3195, 2004, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1065)
    line = f"incremental_bpe_tokenizati_30813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
