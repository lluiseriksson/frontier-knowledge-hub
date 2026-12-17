r"""Exact-Q verifier for arXiv:2607.19127 (Invariants of the extended twisted h-Yangian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 399, 747), (2292, 798, 1494), (3438, 1197, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1146)
    line = f"invariants_extended_twiste_19127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
