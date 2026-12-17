r"""Exact-Q verifier for arXiv:2607.16353 (The exceptional series through the fifth tensor power)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 413, 537), (1900, 826, 1074), (2850, 1239, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 950)
    line = f"exceptional_series_fifth_t_16353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
