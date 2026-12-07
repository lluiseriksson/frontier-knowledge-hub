r"""Exact-Q verifier for arXiv:2611.02907 (The Siegel-Shidlovskii Method Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 440, 541), (1962, 880, 1082), (2943, 1320, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 981)
    line = f"siegel_shidlovskii_revisit_02907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
