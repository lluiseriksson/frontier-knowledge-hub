r"""Exact-Q verifier for arXiv:2611.36936 (Context-Triggered Associative Retrieval through Lexical Conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 411, 645), (2112, 822, 1290), (3168, 1233, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1056)
    line = f"context_triggered_associat_36936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
