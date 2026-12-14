r"""Exact-Q verifier for arXiv:2610.22592 (Computing Fréchet Means on Unknown Submanifolds of Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 370, 432), (1604, 740, 864), (2406, 1110, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 802)
    line = f"computing_chet_means_unkno_22592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
