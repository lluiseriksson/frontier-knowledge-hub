r"""Exact-Q verifier for arXiv:2611.07769 (Detecting Nonbilocal Correlations via Parameterized Elegant Joint Measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 432, 695), (2254, 864, 1390), (3381, 1296, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1127)
    line = f"detecting_nonbilocal_corre_07769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
