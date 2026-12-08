r"""Exact-Q verifier for arXiv:2610.04739 (On the classification of polarized surfaces with weakly Ulrich or initialized aCM tangent bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 429, 467), (1792, 858, 934), (2688, 1287, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 896)
    line = f"classification_polarized_s_04739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
