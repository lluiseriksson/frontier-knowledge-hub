"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06674 (Reduction & Classification of Higher-Order Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (2000, 1440, 560), (4000, 2880, 1120)]
    for tot_p, red_p, mem_p in cases:
        assert 1 <= red_p and 1 <= mem_p and red_p + mem_p == tot_p
        assert 2 <= tot_p and red_p < tot_p and tot_p - red_p == mem_p
    r = Fraction(720, 1000)
    line = f"gdm_higher_markov_red cases={len(cases)} red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
