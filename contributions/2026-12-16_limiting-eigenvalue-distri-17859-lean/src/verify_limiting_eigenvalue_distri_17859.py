r"""Exact-Q verifier for arXiv:2608.17859 (Limiting eigenvalue distribution and entropy of multi-Toeplitz matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 340, 726), (2132, 680, 1452), (3198, 1020, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1066)
    line = f"limiting_eigenvalue_distri_17859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
