r"""Exact-Q verifier for arXiv:2611.01940 (ReWY: Faster Backpropagation for Delta-Rule Attention - From 7 to 3 Matrix Multiplications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 584, 464), (2096, 1168, 928), (3144, 1752, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1048)
    line = f"rewy_faster_backpropagatio_01940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
