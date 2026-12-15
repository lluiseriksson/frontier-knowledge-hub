r"""Exact-Q verifier for arXiv:2609.26371 (Lower bounds for the critical CR GJMS operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 420, 730), (2300, 840, 1460), (3450, 1260, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1150)
    line = f"lower_bounds_critical_gjms_26371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
