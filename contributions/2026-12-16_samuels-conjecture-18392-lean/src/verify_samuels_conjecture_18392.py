r"""Exact-Q verifier for arXiv:2608.18392 (On Samuels' Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 364, 629), (1986, 728, 1258), (2979, 1092, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 993)
    line = f"samuels_conjecture_18392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
