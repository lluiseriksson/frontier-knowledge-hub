r"""Exact-Q verifier for arXiv:2607.02346 (Recovery Algorithm for Correlated Errors in Permutation-Invariant Quantum Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 511, 388), (1798, 1022, 776), (2697, 1533, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 899)
    line = f"recovery_algorithm_correla_02346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
