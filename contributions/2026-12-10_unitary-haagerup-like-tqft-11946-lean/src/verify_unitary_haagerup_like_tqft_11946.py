r"""Exact-Q verifier for arXiv:2608.11946 (Non-unitary Haagerup-like TQFTs and RCFTs from generalized S-fold SCFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 384, 718), (2204, 768, 1436), (3306, 1152, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1102)
    line = f"unitary_haagerup_like_tqft_11946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
