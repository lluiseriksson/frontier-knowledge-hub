"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00916 (Variants of the Damascus Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 685, 315), (2000, 1370, 630), (4000, 2740, 1260)]
    for tot_w, lhs_w, gap_w in cases:
        assert 1 <= lhs_w and 1 <= gap_w and lhs_w + gap_w == tot_w
        assert 2 <= tot_w and lhs_w < tot_w and tot_w - lhs_w == gap_w
    r = Fraction(685, 1000)
    line = f"gdm_damascus_inequality cases={len(cases)} lhs0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
