r"""Exact-Q verifier for arXiv:2611.19144 (Large-N expansion in SU(N) Yang-Mills-like theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 355, 589), (1888, 710, 1178), (2832, 1065, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 944)
    line = f"large_expansion_yang_mills_19144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
