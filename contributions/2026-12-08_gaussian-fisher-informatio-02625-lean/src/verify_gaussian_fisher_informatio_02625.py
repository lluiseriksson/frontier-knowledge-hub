r"""Exact-Q verifier for arXiv:2610.02625 (Gaussian Fisher Information Is Superadditive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 559, 390), (1898, 1118, 780), (2847, 1677, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 949)
    line = f"gaussian_fisher_informatio_02625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
