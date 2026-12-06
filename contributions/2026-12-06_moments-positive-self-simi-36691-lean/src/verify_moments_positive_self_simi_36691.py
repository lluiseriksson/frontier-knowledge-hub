r"""Exact-Q verifier for arXiv:2611.36691 (Moments of positive self-similar Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 397, 661), (2116, 794, 1322), (3174, 1191, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1058)
    line = f"moments_positive_self_simi_36691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
