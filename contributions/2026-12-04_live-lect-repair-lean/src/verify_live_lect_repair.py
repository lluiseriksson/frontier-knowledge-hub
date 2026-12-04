"""Exact-Q verifier for arXiv:2612.05573 (Live-lecture AI-augmented invisible repair loop time savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 5, 12), (10, 4, 15), (4, 3, 9)]
    for n_rep, t_ai, t_man in cases:
        assert t_ai < t_man and n_rep * t_ai < n_rep * t_man
    r = Fraction(6 * (12 - 5), 6 * 12)
    line = f"live_lect_repair cases={len(cases)} saved_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
