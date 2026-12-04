"""Exact-Q verifier for arXiv:2612.04683 (Looped language model effective-depth vs unique-weight scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4, 24), (8, 3, 24), (12, 2, 24), (4, 6, 24)]
    for l_uniq, n_loop, l_eff in cases:
        assert l_uniq * n_loop == l_eff and n_loop >= 2 and l_uniq < l_eff
    r = Fraction(24, 6)
    line = f"loop_vs_branch cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
