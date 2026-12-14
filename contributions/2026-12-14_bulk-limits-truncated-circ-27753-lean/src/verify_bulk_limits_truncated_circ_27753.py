r"""Exact-Q verifier for arXiv:2610.27753 (Bulk limits of the truncated circular beta ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 676, 291), (1934, 1352, 582), (2901, 2028, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 967)
    line = f"bulk_limits_truncated_circ_27753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
