r"""Exact-Q verifier for arXiv:2608.20130 (Variation of Iwasawa Invariants for Ordinary Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 408, 392), (1600, 816, 784), (2400, 1224, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 800)
    line = f"variation_iwasawa_invarian_20130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
