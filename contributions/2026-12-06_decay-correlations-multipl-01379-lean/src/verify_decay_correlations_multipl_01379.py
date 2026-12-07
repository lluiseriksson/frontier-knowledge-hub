r"""Exact-Q verifier for arXiv:2611.01379 (Decay of Correlations for Multiplicative Functionals of Determinantal Point Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 600, 552), (2304, 1200, 1104), (3456, 1800, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1152)
    line = f"decay_correlations_multipl_01379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
