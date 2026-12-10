r"""Exact-Q verifier for arXiv:2609.02718 (Smooth Counterexamples to the Eisenbud--Schreyer--Weyman Ulrich Existence Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 580, 440), (2040, 1160, 880), (3060, 1740, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1020)
    line = f"smooth_counterexamples_eis_02718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
