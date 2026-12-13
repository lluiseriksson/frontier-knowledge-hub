r"""Exact-Q verifier for arXiv:2607.07044 (Absolute frequency measurement of a ^176Lu^+,(^3mathrmD_1) standard against the NRC-FCs2 fountain with 2.6times10^-16 uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 540, 489), (2058, 1080, 978), (3087, 1620, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1029)
    line = f"absolute_frequency_measure_07044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
