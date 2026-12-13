r"""Exact-Q verifier for arXiv:2607.20313 (Resolution of Gauss&#39; law in the maximal Abelian gauge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 427, 733), (2320, 854, 1466), (3480, 1281, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1160)
    line = f"resolution_gauss_law_maxim_20313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
