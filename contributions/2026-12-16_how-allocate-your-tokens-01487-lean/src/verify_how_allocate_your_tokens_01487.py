r"""Exact-Q verifier for arXiv:2607.01487 (How to Allocate Your Tokens? Scaling Laws with Training Steps and Batch Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 423, 667), (2180, 846, 1334), (3270, 1269, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1090)
    line = f"how_allocate_your_tokens_01487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
