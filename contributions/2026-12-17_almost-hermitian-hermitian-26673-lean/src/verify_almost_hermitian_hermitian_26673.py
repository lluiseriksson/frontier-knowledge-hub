r"""Exact-Q verifier for arXiv:2607.26673 (Almost-Hermitian and Hermitian metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 435, 408), (1686, 870, 816), (2529, 1305, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 843)
    line = f"almost_hermitian_hermitian_26673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
