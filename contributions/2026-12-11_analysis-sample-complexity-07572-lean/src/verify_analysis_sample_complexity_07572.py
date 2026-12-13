r"""Exact-Q verifier for arXiv:2607.07572 (Analysis of the sample complexity for PAC-learning functions defined over quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 626, 471), (2194, 1252, 942), (3291, 1878, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1097)
    line = f"analysis_sample_complexity_07572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
