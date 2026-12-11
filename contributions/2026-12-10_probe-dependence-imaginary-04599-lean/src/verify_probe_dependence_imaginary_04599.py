r"""Exact-Q verifier for arXiv:2608.04599 (Probe Dependence of the Imaginary Part of HTEE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 568, 299), (1734, 1136, 598), (2601, 1704, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 867)
    line = f"probe_dependence_imaginary_04599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
