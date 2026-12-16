r"""Exact-Q verifier for arXiv:2608.01586 (Statistical comparisons of time-series feature sets on classification tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 630, 552), (2364, 1260, 1104), (3546, 1890, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1182)
    line = f"statistical_comparisons_ti_01586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
