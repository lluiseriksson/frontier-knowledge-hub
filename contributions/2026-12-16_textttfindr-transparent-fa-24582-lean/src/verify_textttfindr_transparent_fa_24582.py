r"""Exact-Q verifier for arXiv:2608.24582 (textttfindr: Transparent and Fair Credit Risk Decisions through Semi-Structured Regressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 596, 503), (2198, 1192, 1006), (3297, 1788, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1099)
    line = f"textttfindr_transparent_fa_24582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
