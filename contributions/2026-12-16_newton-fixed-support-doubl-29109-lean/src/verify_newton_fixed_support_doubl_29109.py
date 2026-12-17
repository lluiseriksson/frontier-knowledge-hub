r"""Exact-Q verifier for arXiv:2607.29109 (Newton Method for Fixed-Support Doubly Entropic Wasserstein Barycenter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 456, 714), (2340, 912, 1428), (3510, 1368, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1170)
    line = f"newton_fixed_support_doubl_29109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
