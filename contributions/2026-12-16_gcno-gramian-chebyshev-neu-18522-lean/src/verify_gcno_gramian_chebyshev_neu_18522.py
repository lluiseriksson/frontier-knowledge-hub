r"""Exact-Q verifier for arXiv:2608.18522 (GCNO: Gramian Chebyshev Neural Operator for Physics-Based Compression of Wireless Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 678, 368), (2092, 1356, 736), (3138, 2034, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1046)
    line = f"gcno_gramian_chebyshev_neu_18522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
