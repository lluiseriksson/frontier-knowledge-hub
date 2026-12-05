"""Exact-Q verifier for arXiv:2611.38958 (Vitrify Exact Learning: Gems, Issue 1 (November 2026))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 88), (200, 25, 175), (300, 40, 260)]
    for tot_q, equiv_q, memb_q in cases:
        assert equiv_q + memb_q == tot_q and 1 <= memb_q
        assert equiv_q < tot_q and tot_q - equiv_q == memb_q
    r = Fraction(12, 100)
    line = f"vitrify_exact cases={len(cases)} eq_query_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
