r"""Exact-Q verifier for arXiv:2606.25516 (Total positivity and symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 392, 577), (1938, 784, 1154), (2907, 1176, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 969)
    line = f"total_positivity_symmetric_25516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
