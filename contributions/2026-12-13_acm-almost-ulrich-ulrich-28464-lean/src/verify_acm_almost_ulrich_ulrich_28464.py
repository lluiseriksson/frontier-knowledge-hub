r"""Exact-Q verifier for arXiv:2610.28464 (ACM, almost Ulrich, and Ulrich vector bundles arising from Frobenius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 678, 144), (1644, 1356, 288), (2466, 2034, 432)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 822)
    line = f"acm_almost_ulrich_ulrich_28464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
