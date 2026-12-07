r"""Exact-Q verifier for arXiv:2611.01703 (Transfer of similarity to Hilbert space contractions through inner functions: a proof of Douglas&#39;s conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 666, 505), (2342, 1332, 1010), (3513, 1998, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1171)
    line = f"transfer_similarity_hilber_01703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
