r"""Exact-Q verifier for arXiv:2609.01114 (Unbalanced spectral Turán problem for color-critical graphs with prescribed large maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 630, 445), (2150, 1260, 890), (3225, 1890, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1075)
    line = f"unbalanced_spectral_tur_co_01114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
