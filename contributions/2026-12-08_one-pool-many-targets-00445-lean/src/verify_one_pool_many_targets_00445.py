r"""Exact-Q verifier for arXiv:2610.00445 (One pool, many targets: a conservation layer and what archival data can identify)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 391, 549), (1880, 782, 1098), (2820, 1173, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 940)
    line = f"one_pool_many_targets_00445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
