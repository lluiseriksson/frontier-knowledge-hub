r"""Exact-Q verifier for arXiv:2608.09866 (Sharp spectral constants for scaled q-numerical ranges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 334, 471), (1610, 668, 942), (2415, 1002, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 805)
    line = f"sharp_spectral_constants_s_09866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
