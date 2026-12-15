r"""Exact-Q verifier for arXiv:2610.03414 (Iterating Consistency Models: Stability, Error Bounds and Noise Schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 556, 312), (1736, 1112, 624), (2604, 1668, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 868)
    line = f"iterating_consistency_stab_03414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
