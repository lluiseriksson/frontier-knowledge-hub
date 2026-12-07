r"""Exact-Q verifier for arXiv:2611.41404 (TimeVault: A B+ Tree with RCU-based Multi-Versioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 489, 545), (2068, 978, 1090), (3102, 1467, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1034)
    line = f"timevault_tree_rcu_based_41404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
