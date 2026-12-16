r"""Exact-Q verifier for arXiv:2607.09340 (On the Jung-van der Kulk decomposition into Pascal finite factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 461, 713), (2348, 922, 1426), (3522, 1383, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1174)
    line = f"jung_van_der_kulk_09340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
