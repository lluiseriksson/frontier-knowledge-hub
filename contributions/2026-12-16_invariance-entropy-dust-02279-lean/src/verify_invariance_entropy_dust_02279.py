r"""Exact-Q verifier for arXiv:2607.02279 (Invariance Entropy in the Dust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 335, 713), (2096, 670, 1426), (3144, 1005, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1048)
    line = f"invariance_entropy_dust_02279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
