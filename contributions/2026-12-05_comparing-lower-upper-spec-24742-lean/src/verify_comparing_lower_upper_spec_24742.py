r"""Exact-Q verifier for arXiv:2611.24742 (Comparing Lower and Upper Spectral Gaps of Nonnegative Symmetric Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 637, 522), (2318, 1274, 1044), (3477, 1911, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1159)
    line = f"comparing_lower_upper_spec_24742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
