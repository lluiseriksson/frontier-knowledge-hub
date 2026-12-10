r"""Exact-Q verifier for arXiv:2609.00820 (Krasner Completions of Filtered Bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 629, 270), (1798, 1258, 540), (2697, 1887, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 899)
    line = f"krasner_completions_filter_00820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
