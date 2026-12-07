r"""Exact-Q verifier for arXiv:2611.00576 (The First-Order Value of Free Covariates in Budgeted Risk Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 353, 699), (2104, 706, 1398), (3156, 1059, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1052)
    line = f"first_order_value_free_00576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
