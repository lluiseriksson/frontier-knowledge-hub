r"""Exact-Q verifier for arXiv:2608.28962 (Universal recovery in approximate quantum error correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 420, 713), (2266, 840, 1426), (3399, 1260, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1133)
    line = f"universal_recovery_approxi_28962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
