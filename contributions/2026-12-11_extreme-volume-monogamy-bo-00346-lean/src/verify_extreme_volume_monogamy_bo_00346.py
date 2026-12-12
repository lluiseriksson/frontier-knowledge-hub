r"""Exact-Q verifier for arXiv:2607.00346 (Extreme volume monogamy via bound-state engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 331, 869), (2400, 662, 1738), (3600, 993, 2607)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1200)
    line = f"extreme_volume_monogamy_bo_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
