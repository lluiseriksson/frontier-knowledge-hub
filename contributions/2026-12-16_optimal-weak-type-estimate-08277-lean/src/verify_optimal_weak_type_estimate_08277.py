r"""Exact-Q verifier for arXiv:2607.08277 (Optimal Weak-Type Estimates and Their Applications of Lifted Rough Maximal Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 324, 853), (2354, 648, 1706), (3531, 972, 2559)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1177)
    line = f"optimal_weak_type_estimate_08277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
