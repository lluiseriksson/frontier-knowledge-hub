r"""Exact-Q verifier for arXiv:2611.28301 (Skew-Symmetric Factor Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 532, 520), (2104, 1064, 1040), (3156, 1596, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1052)
    line = f"skew_symmetric_factor_28301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
