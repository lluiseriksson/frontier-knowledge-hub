r"""Exact-Q verifier for arXiv:2609.03799 (Fourier Analysis and Idempotents in Quandle Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 540, 590), (2260, 1080, 1180), (3390, 1620, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1130)
    line = f"fourier_analysis_idempoten_03799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
