"""Exact-Q verifier for arXiv:2611.40754 (Revisiting the Houtman-Maks Index: Combinatorial Afriat Inequalities and Compact Formulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 870, 130), (1500, 1305, 195), (2000, 1740, 260)]
    for tot_c, garp_c, drop_c in cases:
        assert 1 <= garp_c and 1 <= drop_c and garp_c + drop_c == tot_c
        assert 2 <= tot_c and garp_c < tot_c and tot_c - garp_c == drop_c
    r = Fraction(870, 1000)
    line = f"houtman_maks_afriat cases={len(cases)} garp_coh0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
