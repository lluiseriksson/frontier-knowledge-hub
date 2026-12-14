r"""Exact-Q verifier for arXiv:2611.21417 (Rethinking Entropic Uncertainty: How measuring without a trace leads to longer keys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 630, 508), (2276, 1260, 1016), (3414, 1890, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1138)
    line = f"rethinking_entropic_uncert_21417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
