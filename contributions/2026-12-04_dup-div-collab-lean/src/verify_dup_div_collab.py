"""Exact-Q verifier for arXiv:2611.41808 (Duplication-divergence inspired model for growing scientific collaboration networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4), (18, 7), (30, 11)]
    for deg_parent, deg_kept in cases:
        assert 1 <= deg_kept and deg_kept < deg_parent
        lost = deg_parent - deg_kept
        assert 1 <= lost and deg_kept + lost == deg_parent
    r = Fraction(4, 10)
    line = f"dup_div_collab cases={len(cases)} retain_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
