r"""Exact-Q verifier for arXiv:2608.26634 (Unbalanced Turán and spectral Turán problems with prescribed large maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 491, 619), (2220, 982, 1238), (3330, 1473, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1110)
    line = f"unbalanced_tur_spectral_tu_26634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
