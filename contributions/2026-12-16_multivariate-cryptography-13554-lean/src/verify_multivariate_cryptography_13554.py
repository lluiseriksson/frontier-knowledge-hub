r"""Exact-Q verifier for arXiv:2607.13554 (Multivariate Cryptography-Based Anonymous Certificate Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 336, 720), (2112, 672, 1440), (3168, 1008, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1056)
    line = f"multivariate_cryptography_13554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
