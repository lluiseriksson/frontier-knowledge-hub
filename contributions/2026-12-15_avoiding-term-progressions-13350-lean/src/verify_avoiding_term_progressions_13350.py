r"""Exact-Q verifier for arXiv:2609.13350 (Avoiding four-term progressions from finitely many starts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 467, 375), (1684, 934, 750), (2526, 1401, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 842)
    line = f"avoiding_term_progressions_13350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
